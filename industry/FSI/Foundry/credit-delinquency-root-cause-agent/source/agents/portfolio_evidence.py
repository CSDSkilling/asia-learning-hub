import json
import math
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parents[2]
MONTHS = ["2026-01", "2026-02", "2026-03", "2026-04"]
PRODUCT = "Unsecured Personal Loan"
CHANNEL = "Digital"
DPD_COLUMN = "ever_30dpd_within_90d"
SCORE_BANDS = ["660-699", "700-739", "740-779", "780+"]
TICKET_THRESHOLD_USD = 15000

LOAN_COLUMNS = [
    "loan_id", "vintage_month", "origination_date", "product", "channel",
    "loan_amount_usd", "credit_score_band", "dti_pct",
    "income_verification_method", "campaign_code", "prelaunch_risk_review",
    "review_team", DPD_COLUMN,
]
PORTFOLIO_COLUMNS = [
    "vintage_month", "product", "channel", "loans_booked",
    "booked_principal_usd", "avg_loan_amount_usd", "avg_apr_pct",
    "approval_rate", "early_dq_actual_90d",
]
RISK_COLUMNS = [
    "vintage_month", "product", "channel", "early_dq_target_90d",
    "early_dq_actual_90d", "customer_complaints", "verification_vendor",
    "verification_service", "risk_rating",
]
ALLOWED = {
    "income_verification_method": {
        "verified_payroll", "verified_bank", "stated_fallback",
    },
    "campaign_code": {"CAMP-STD", "CAMP-SPRING"},
    "prelaunch_risk_review": {"approved", "conditional"},
    "review_team": {"AUTO", "TEAM-A", "TEAM-B", "TEAM-C", "TEAM-D"},
    "credit_score_band": set(SCORE_BANDS),
}
CAMPAIGN_REVIEWS = {
    "CAMP-STD": {"prelaunch_risk_review": "approved", "conditions": {}},
    "CAMP-SPRING": {
        "prelaunch_risk_review": "conditional",
        "conditions": {
            "stated_fallback_share_pct_max": 10.0,
            "credit_score_660_699_share_pct_max": 30.0,
        },
    },
}
MONTHLY_ANCHORS = {
    "2026-01": (1000, 20, 60, 5),
    "2026-02": (1000, 25, 110, 10),
    "2026-03": (1000, 48, 380, 38),
    "2026-04": (1000, 21, 70, 6),
}
TARGET_RISK_ANCHORS = {
    "2026-01": ("Low", 19),
    "2026-02": ("Medium", 24),
    "2026-03": ("High", 47),
    "2026-04": ("Low", 21),
}
FIRST_SEEN = {"CAMP-SPRING": "2026-03-02", "TEAM-D": "2026-03-11"}


def _group_rates(frame: pd.DataFrame, keys: list[str]) -> pd.DataFrame:
    return (
        frame.groupby(keys, sort=True)
        .agg(loans=(DPD_COLUMN, "size"), delinquent=(DPD_COLUMN, "sum"))
        .reset_index()
    )


def _pct(delinquent: int, loans: int) -> float | None:
    return None if loans == 0 else round(100.0 * delinquent / loans, 2)


def _exact_integer(value: object, field: str) -> int:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field} must be an integer.") from exc
    if not math.isfinite(number) or not number.is_integer():
        raise ValueError(f"{field} must be an integer.")
    return int(number)


def _read_and_validate_shapes() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    loans = pd.read_csv(BASE / "data" / "loan_originations.csv")
    portfolio = pd.read_csv(BASE / "data" / "portfolio_monthly_summary.csv")
    risk = pd.read_csv(BASE / "data" / "risk_monitoring_metrics.csv")
    if loans.shape != (4000, 13) or loans.columns.tolist() != LOAN_COLUMNS:
        raise ValueError(
            "loan_originations.csv: require 4,000 rows and the 13 documented columns."
        )
    if portfolio.shape != (16, 9) or portfolio.columns.tolist() != PORTFOLIO_COLUMNS:
        raise ValueError(
            "portfolio_monthly_summary.csv: require 16 rows and 9 documented columns."
        )
    if risk.shape != (16, 9) or risk.columns.tolist() != RISK_COLUMNS:
        raise ValueError(
            "risk_monitoring_metrics.csv: require 16 rows and 9 documented columns."
        )
    if loans.isna().any().any() or portfolio.isna().any().any() or risk.isna().any().any():
        raise ValueError("The supplied CSV files must not contain null values.")
    if loans["loan_id"].duplicated().any():
        raise ValueError("loan_originations.csv: loan_id values must be unique.")
    key = ["vintage_month", "product", "channel"]
    if portfolio.duplicated(key).any() or risk.duplicated(key).any():
        raise ValueError(
            "Monthly CSV files require a unique (vintage_month, product, channel) key."
        )
    return loans, portfolio, risk


def _prepare_loans(loans: pd.DataFrame) -> None:
    if not (
        loans["product"].eq(PRODUCT).all()
        and loans["channel"].eq(CHANNEL).all()
        and loans["vintage_month"].isin(MONTHS).all()
    ):
        raise ValueError(
            "All 4,000 loan rows must be Digital Unsecured Personal Loan records "
            "for 2026-01 through 2026-04."
        )
    dates = pd.to_datetime(
        loans["origination_date"], format="%Y-%m-%d", errors="raise"
    )
    if (
        not dates.dt.strftime("%Y-%m").eq(loans["vintage_month"]).all()
        or dates.dt.dayofweek.ge(5).any()
        or dates.dt.strftime("%Y-%m-%d").eq("2026-01-01").any()
    ):
        raise ValueError(
            "origination_date must be a business day matching vintage_month; "
            "2026-01-01 is excluded."
        )
    if not loans["vintage_month"].value_counts().reindex(
        MONTHS, fill_value=0
    ).eq(1000).all():
        raise ValueError("Each vintage_month must contain exactly 1,000 loans.")
    for column, values in ALLOWED.items():
        if not loans[column].isin(values).all():
            raise ValueError(f"{column}: unexpected value; expected {sorted(values)}.")
    for month in MONTHS:
        methods = set(
            loans.loc[
                loans["vintage_month"].eq(month), "income_verification_method"
            ]
        )
        if methods != ALLOWED["income_verification_method"]:
            raise ValueError(f"{month}: each income verification method must be present.")
    if (
        not pd.api.types.is_integer_dtype(loans[DPD_COLUMN])
        or not loans[DPD_COLUMN].isin([0, 1]).all()
        or not pd.api.types.is_integer_dtype(loans["loan_amount_usd"])
        or not loans["loan_amount_usd"].gt(0).all()
        or not loans["loan_amount_usd"].mod(500).eq(0).all()
        or not loans["dti_pct"].between(8.0, 43.0).all()
    ):
        raise ValueError(
            "Loan outcome must be 0/1, loan_amount_usd must be a positive $500 "
            "multiple, and dti_pct must be 8.0-43.0."
        )
    for campaign, metadata in CAMPAIGN_REVIEWS.items():
        rows = loans.loc[loans["campaign_code"].eq(campaign)]
        if rows.empty or not rows["prelaunch_risk_review"].eq(
            metadata["prelaunch_risk_review"]
        ).all():
            raise ValueError(
                f"Campaign {campaign} must map only to "
                f"prelaunch_risk_review={metadata['prelaunch_risk_review']}."
            )
    for identifier, first_seen in FIRST_SEEN.items():
        column = "campaign_code" if identifier == "CAMP-SPRING" else "review_team"
        if loans.loc[loans[column].eq(identifier), "origination_date"].min() != first_seen:
            raise ValueError(f"{identifier} must first appear on {first_seen}.")

    loans["verification_group"] = loans["income_verification_method"].map(
        {
            "verified_payroll": "verified",
            "verified_bank": "verified",
            "stated_fallback": "stated_fallback",
        }
    )
    loans["half_month"] = dates.dt.day.le(15).map({True: "H1", False: "H2"})


def _validate_monthly_anchors(loans: pd.DataFrame) -> None:
    for month, expected in MONTHLY_ANCHORS.items():
        rows = loans.loc[loans["vintage_month"].eq(month)]
        fallback = rows.loc[rows["verification_group"].eq("stated_fallback")]
        actual = (
            len(rows), int(rows[DPD_COLUMN].sum()),
            len(fallback), int(fallback[DPD_COLUMN].sum()),
        )
        if actual != expected:
            raise ValueError(
                f"{month}: monthly counts changed; expected {expected}, got {actual}."
            )


def _validate_scenario_shape(loans: pd.DataFrame) -> None:
    for group in ("verified", "stated_fallback", "overall"):
        rows = loans if group == "overall" else loans.loc[
            loans["verification_group"].eq(group)
        ]
        rates = _group_rates(
            rows, ["credit_score_band"]
        ).set_index("credit_score_band")
        ordered = [
            rates.at[band, "delinquent"] / rates.at[band, "loans"]
            for band in SCORE_BANDS
        ]
        if not all(left > right for left, right in zip(ordered, ordered[1:])):
            raise ValueError(
                f"{group}: credit_score_band delinquency rates must decrease "
                "from 660-699 through 780+."
            )

    spring = loans.loc[loans["campaign_code"].eq("CAMP-SPRING")]
    monthly_mix = spring.groupby(
        ["vintage_month", "credit_score_band"]
    ).size().unstack(fill_value=0)
    for month in ("2026-03", "2026-04"):
        monthly_loans = len(spring.loc[spring["vintage_month"].eq(month)])
        if monthly_loans != 400:
            raise ValueError(
                f"{month}: CAMP-SPRING must contain exactly 400 booked loans."
            )
        if monthly_mix.at[month, "660-699"] / monthly_loans > 0.30:
            raise ValueError(f"{month}: CAMP-SPRING 660-699 mix must not exceed 30%.")

    team_d = loans.loc[loans["review_team"].eq("TEAM-D")]
    if not team_d["verification_group"].eq("verified").all():
        raise ValueError(
            "TEAM-D onboarding records must use verified-income queues only."
        )

    fallback = loans.loc[loans["verification_group"].eq("stated_fallback")]
    for month in ("2026-02", "2026-03", "2026-04"):
        rows = fallback.loc[fallback["vintage_month"].eq(month)]
        above = rows.loc[rows["loan_amount_usd"].gt(TICKET_THRESHOLD_USD)]
        at_or_below = rows.loc[
            rows["loan_amount_usd"].le(TICKET_THRESHOLD_USD)
        ]
        if above.empty:
            raise ValueError(
                f"{month}: fallback >${TICKET_THRESHOLD_USD:,} bucket must not be empty."
            )
        if above[DPD_COLUMN].mean() <= at_or_below[DPD_COLUMN].mean():
            raise ValueError(
                f"{month}: fallback delinquencies above ${TICKET_THRESHOLD_USD:,} "
                "must have a higher rate than the fallback group at or below it."
            )


def _reconcile_monthly_csvs(
    loans: pd.DataFrame, portfolio: pd.DataFrame, risk: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    key = ["vintage_month", "product", "channel"]
    portfolio = portfolio.set_index(key).sort_index()
    risk = risk.set_index(key).sort_index()
    if not portfolio.index.equals(risk.index):
        raise ValueError("Monthly CSV files must contain the same product/channel keys.")
    for index in portfolio.index:
        if not math.isclose(
            float(portfolio.at[index, "early_dq_actual_90d"]),
            float(risk.at[index, "early_dq_actual_90d"]),
            abs_tol=1e-12,
        ):
            raise ValueError(f"{index}: monthly actual early-delinquency rates differ.")

    target_keys = [(month, PRODUCT, CHANNEL) for month in MONTHS]
    for month in MONTHS:
        key = (month, PRODUCT, CHANNEL)
        rows = loans.loc[loans["vintage_month"].eq(month)]
        portfolio_row = portfolio.loc[key]
        risk_row = risk.loc[key]
        principal = int(rows["loan_amount_usd"].sum())
        if (
            _exact_integer(portfolio_row["loans_booked"], f"{month}.loans_booked") != 1000
            or _exact_integer(
                portfolio_row["booked_principal_usd"],
                f"{month}.booked_principal_usd",
            ) != principal
            or not math.isclose(
                float(portfolio_row["avg_loan_amount_usd"]),
                principal / 1000,
                abs_tol=1e-9,
            )
            or not math.isclose(
                float(portfolio_row["early_dq_actual_90d"]),
                float(rows[DPD_COLUMN].mean()),
                abs_tol=1e-12,
            )
            or not math.isclose(
                float(risk_row["early_dq_target_90d"]), 0.025, abs_tol=1e-12
            )
            or str(risk_row["verification_vendor"]) != "Vendor VerifiCore"
            or str(risk_row["verification_service"]) != "Payroll & Bank Verification"
        ):
            raise ValueError(
                f"{month}: loan-level counts, principal, and early-delinquency rate "
                "must reconcile to both monthly CSV target rows."
            )
        expected_rating, expected_complaints = TARGET_RISK_ANCHORS[month]
        if (
            str(risk_row["risk_rating"]) != expected_rating
            or _exact_integer(
                risk_row["customer_complaints"], f"{month}.customer_complaints"
            )
            != expected_complaints
        ):
            raise ValueError(
                f"{month}: target risk rating or complaint count changed."
            )

    product_index = risk.index.get_level_values("product")
    channel_index = risk.index.get_level_values("channel")
    comparison = risk.loc[
        ~((product_index == PRODUCT) & (channel_index == CHANNEL))
    ]
    if not (
        (
            comparison["early_dq_actual_90d"].astype(float)
            < comparison["early_dq_target_90d"].astype(float)
        ).all()
        and comparison["risk_rating"].eq("Low").all()
    ):
        raise ValueError(
            "Comparison products must stay below target with risk_rating=Low."
        )
    return portfolio.loc[target_keys], risk.loc[target_keys]


def _kitagawa_decomposition(loans: pd.DataFrame) -> dict[str, float]:
    jan = loans.loc[loans["vintage_month"].eq("2026-01")]
    mar = loans.loc[loans["vintage_month"].eq("2026-03")]
    jan_fallback = jan.loc[jan["verification_group"].eq("stated_fallback")]
    jan_verified = jan.loc[jan["verification_group"].eq("verified")]
    mar_fallback = mar.loc[mar["verification_group"].eq("stated_fallback")]
    mar_verified = mar.loc[mar["verification_group"].eq("verified")]

    jan_fallback_share = len(jan_fallback) / len(jan)
    mar_fallback_share = len(mar_fallback) / len(mar)
    jan_fallback_rate = float(jan_fallback[DPD_COLUMN].mean())
    mar_fallback_rate = float(mar_fallback[DPD_COLUMN].mean())
    jan_verified_rate = float(jan_verified[DPD_COLUMN].mean())
    mar_verified_rate = float(mar_verified[DPD_COLUMN].mean())
    mix_effect = (
        (mar_fallback_share - jan_fallback_share)
        * (
            jan_fallback_rate + mar_fallback_rate
            - jan_verified_rate - mar_verified_rate
        )
        / 2
        * 100
    )
    fallback_rate_effect = (
        (jan_fallback_share + mar_fallback_share)
        / 2
        * (mar_fallback_rate - jan_fallback_rate)
        * 100
    )
    verified_rate_effect = (
        ((1 - jan_fallback_share) + (1 - mar_fallback_share))
        / 2
        * (mar_verified_rate - jan_verified_rate)
        * 100
    )
    total_change = (
        float(mar[DPD_COLUMN].mean()) - float(jan[DPD_COLUMN].mean())
    ) * 100
    return {
        "total_change_pp": round(total_change, 2),
        "fallback_mix_effect_pp": round(mix_effect, 2),
        "fallback_mix_share_of_total_pct": round(100 * mix_effect / total_change, 1),
        "rate_effect_pp": round(fallback_rate_effect + verified_rate_effect, 2),
        "fallback_rate_effect_pp": round(fallback_rate_effect, 2),
        "verified_rate_effect_pp": round(verified_rate_effect, 2),
    }


def _rate_records(frame: pd.DataFrame, keys: list[str]) -> list[dict]:
    records = []
    for row in _group_rates(frame, keys).itertuples(index=False):
        record = {
            key: getattr(row, key) for key in keys
        }
        record.update(
            loans=int(row.loans),
            delinquent=int(row.delinquent),
            early_dq_rate_pct=_pct(int(row.delinquent), int(row.loans)),
        )
        records.append(record)
    return records


def _build_evidence(
    loans: pd.DataFrame,
    target_risk: pd.DataFrame,
) -> dict[str, object]:
    target_risk = target_risk.reset_index()
    vintage = _rate_records(loans, ["vintage_month"])
    for record in vintage:
        month = record["vintage_month"]
        fallback = loans.loc[
            loans["vintage_month"].eq(month)
            & loans["verification_group"].eq("stated_fallback")
        ]
        record["stated_fallback_share_pct"] = _pct(
            len(fallback), record["loans"]
        )

    half_month = []
    for row in _group_rates(
        loans, ["vintage_month", "half_month"]
    ).itertuples(index=False):
        fallback = loans.loc[
            loans["vintage_month"].eq(row.vintage_month)
            & loans["half_month"].eq(row.half_month)
            & loans["verification_group"].eq("stated_fallback")
        ]
        half_month.append({
            "period": f"{row.vintage_month} {row.half_month}",
            "loans": int(row.loans),
            "delinquent": int(row.delinquent),
            "early_dq_rate_pct": _pct(int(row.delinquent), int(row.loans)),
            "stated_fallback_loans": len(fallback),
            "stated_fallback_share_pct": _pct(len(fallback), int(row.loans)),
        })

    campaign_metadata = {
        campaign: {
            "prelaunch_risk_review": metadata["prelaunch_risk_review"],
            "scope": "campaign_level_once",
            "conditions": metadata["conditions"],
            "first_seen": str(
                loans.loc[
                    loans["campaign_code"].eq(campaign), "origination_date"
                ].min()
            ),
        }
        for campaign, metadata in CAMPAIGN_REVIEWS.items()
    }

    score_band_mix = []
    for campaign in sorted(CAMPAIGN_REVIEWS):
        rows = loans.loc[loans["campaign_code"].eq(campaign)]
        for record in _rate_records(rows, ["credit_score_band"]):
            record.update(
                campaign_code=campaign,
                share_pct=_pct(record["loans"], len(rows)),
            )
            record.pop("delinquent")
            record.pop("early_dq_rate_pct")
            score_band_mix.append(record)

    team_scorecard = []
    for record in _rate_records(
        loans, ["vintage_month", "review_team"]
    ):
        rows = loans.loc[
            loans["vintage_month"].eq(record["vintage_month"])
            & loans["review_team"].eq(record["review_team"])
        ]
        verified = rows.loc[rows["verification_group"].eq("verified")]
        fallback = rows.loc[rows["verification_group"].eq("stated_fallback")]
        record.update(
            verified_loans=len(verified),
            verified_delinquent=int(verified[DPD_COLUMN].sum()),
            fallback_share_pct=_pct(len(fallback), record["loans"]),
        )
        team_scorecard.append(record)

    fallback = loans.loc[loans["verification_group"].eq("stated_fallback")]
    ticket_rows = []
    for month in MONTHS:
        rows = fallback.loc[fallback["vintage_month"].eq(month)]
        for label, part in (
            (">15000", rows.loc[rows["loan_amount_usd"].gt(TICKET_THRESHOLD_USD)]),
            ("<=15000", rows.loc[rows["loan_amount_usd"].le(TICKET_THRESHOLD_USD)]),
        ):
            ticket_rows.append({
                "vintage_month": month,
                "loan_amount_bucket": label,
                "loans": len(part),
                "delinquent": int(part[DPD_COLUMN].sum()),
                "early_dq_rate_pct": _pct(
                    int(part[DPD_COLUMN].sum()), len(part)
                ),
            })

    return {
        "scope": (
            "Contoso Bank, Digital Unsecured Personal Loan, 2026-01 through "
            "2026-04; 4,000 booked loans, USD"
        ),
        "metric_definition": (
            "ever_30dpd_within_90d: count of booked loans that reached at least "
            "30 DPD at any time within 90 calendar days of origination; as-of "
            "2026-08-05; loan-count cohort rate, not a day-90 snapshot, charge-off, "
            "or 90+ DPD NPL"
        ),
        "monitoring_target_pct": 100 * float(
            target_risk["early_dq_target_90d"].iloc[0]
        ),
        "sources": {
            "data/loan_originations.csv": LOAN_COLUMNS,
            "data/portfolio_monthly_summary.csv": PORTFOLIO_COLUMNS,
            "data/risk_monitoring_metrics.csv": RISK_COLUMNS,
        },
        "vintage_scorecard": vintage,
        "half_month_trend": half_month,
        "verification_by_vintage": _rate_records(
            loans, ["vintage_month", "verification_group"]
        ),
        "rate_mix_decomposition_mar_vs_jan": _kitagawa_decomposition(loans),
        "campaign_metadata": campaign_metadata,
        "campaign_verification_by_vintage": _rate_records(
            loans, ["vintage_month", "campaign_code", "verification_group"]
        ),
        "score_band_mix_by_campaign": score_band_mix,
        "score_band_outcomes": _rate_records(
            loans, ["verification_group", "credit_score_band"]
        ),
        "team_scorecard": team_scorecard,
        "team_first_seen": {
            team: str(
                loans.loc[loans["review_team"].eq(team), "origination_date"].min()
            )
            for team in sorted(loans["review_team"].unique())
        },
        "fallback_ticket_size": {
            "threshold_usd": TICKET_THRESHOLD_USD,
            "rows": ticket_rows,
        },
        "unavailable_evidence": [
            "decision-engine change tickets",
            "Vendor VerifiCore timeout and fail-open logs",
            "current fallback KRI thresholds, alert history, and escalation records",
            "borrower cash-flow or reverified income evidence",
            "default reason codes (never-paid or fraud versus ability-to-pay)",
            "device and contact linkage records",
            "controlled matched-condition campaign and TEAM-D QA sampling",
        ],
    }


def build_portfolio_evidence() -> str:
    loans, portfolio, risk = _read_and_validate_shapes()
    _prepare_loans(loans)
    _validate_monthly_anchors(loans)
    _validate_scenario_shape(loans)
    target_portfolio, target_risk = _reconcile_monthly_csvs(
        loans, portfolio, risk
    )
    payload = json.dumps(
        _build_evidence(loans, target_risk),
        allow_nan=False,
        separators=(",", ":"),
    )
    if len(payload.encode("utf-8")) > 12 * 1024:
        raise ValueError("Portfolio evidence JSON exceeds the 12 KiB model budget.")
    return payload
