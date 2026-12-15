import json
from pathlib import Path

import numpy as np
import pandas as pd
from agent_framework import Agent, tool
from agent_framework.foundry import FoundryChatClient

BASE = Path(__file__).resolve().parents[2]
WEEKS = ["2025-W19", "2025-W20", "2025-W21", "2025-W22"]
STORES = {
    "S101": "Harbor Central",
    "S102": "Pine Street",
    "S103": "Riverside",
    "S104": "Hillcrest",
}
STYLES = {
    "FW-101": "Everyday Trainer",
    "FW-102": "Canvas Sneaker",
    "FW-103": "Trail Runner",
    "FW-104": "Commuter Loafer",
    "FW-105": "Weather Boot",
}
SIZE_GROUPS = ["US 7-8", "US 9-10", "US 11-12", "Wide (10W-12W)"]
TAIL_SIZE_GROUPS = ["US 11-12", "Wide (10W-12W)"]

WEEKLY_COLUMNS = [
    "week",
    "store_id",
    "store_name",
    "region",
    "category",
    "net_sales_usd",
    "sales_target_usd",
    "units_sold",
    "gross_margin_pct",
    "promo_active",
]
PROMO_COLUMNS = [
    "promo_id",
    "promo_name",
    "category",
    "start_week",
    "end_week",
    "discount_pct",
    "stores",
    "budget_usd",
    "status",
]
FEEDBACK_COLUMNS = ["week", "store_id", "store_name", "category", "feedback"]
DAILY_COLUMNS = [
    "week",
    "date",
    "store_id",
    "store_name",
    "style_id",
    "style_name",
    "size_group",
    "opening_stock",
    "delivery_units",
    "units_sold",
    "net_sales_usd",
]
OPS_COLUMNS = [
    "week",
    "date",
    "store_id",
    "store_name",
    "footwear_delivery_status",
    "store_foot_traffic",
    "footwear_dept_lead",
]


def _read_csv(name: str, columns: list[str], rows: int) -> pd.DataFrame:
    frame = pd.read_csv(BASE / "data" / name)
    if frame.columns.tolist() != columns:
        raise ValueError(f"{name}: unexpected columns.")
    if frame.shape[0] != rows or frame.isna().any().any():
        raise ValueError(f"{name}: expected {rows} complete rows.")
    return frame


def _validate_dates(frame: pd.DataFrame, name: str) -> pd.DataFrame:
    dates = pd.to_datetime(frame["date"], format="%Y-%m-%d", errors="raise")
    expected = pd.date_range("2025-05-05", "2025-06-01", freq="D")
    if sorted(dates.dt.strftime("%Y-%m-%d").unique().tolist()) != expected.strftime(
        "%Y-%m-%d"
    ).tolist():
        raise ValueError(f"{name}: expected one 2025-W19 through 2025-W22 calendar.")
    calculated_week = "2025-W" + dates.dt.isocalendar().week.astype(str).str.zfill(2)
    if not calculated_week.eq(frame["week"]).all():
        raise ValueError(f"{name}: date and ISO week labels disagree.")
    return frame.assign(parsed_date=dates)


def _pct(numerator: float, denominator: float) -> float:
    return round(100 * numerator / denominator, 4) if denominator else 0.0


def _records(frame: pd.DataFrame) -> list[dict]:
    return json.loads(frame.to_json(orient="records"))


def _price_change_signal(w20: pd.Series, w21: pd.Series) -> dict[str, str]:
    return {
        "signal": (
            "Riverside average selling price changed from "
            f"{w20['average_selling_price_usd']:.2f} USD in W20 to "
            f"{w21['average_selling_price_usd']:.2f} USD in W21"
        ),
        "interpretation": (
            "Peer behavior differs by store; the supplied files do not explain "
            "Riverside's average-price change."
        ),
    }


def _validate_delivery_status(
    daily: pd.DataFrame, ops: pd.DataFrame
) -> pd.DataFrame:
    deliveries = (
        daily.assign(delivery_positive=daily["delivery_units"].gt(0))
        .groupby(["store_id", "date", "week"], as_index=False)
        .agg(
            delivery_units=("delivery_units", "sum"),
            positive_size_groups=("delivery_positive", "sum"),
        )
    )
    delivery_check = deliveries.merge(
        ops[["store_id", "date", "week", "footwear_delivery_status"]],
        on=["store_id", "date", "week"],
        how="left",
        validate="one_to_one",
    )
    parsed = pd.to_datetime(delivery_check["date"], format="%Y-%m-%d")
    delivery_day = parsed.dt.day_of_week.isin([1, 4])
    expected = pd.Series(index=delivery_check.index, dtype="object")
    expected.loc[~delivery_day] = "none_due"
    expected.loc[
        delivery_day & delivery_check["delivery_units"].eq(0)
    ] = "missed"
    expected.loc[
        delivery_day
        & delivery_check["delivery_units"].gt(0)
        & delivery_check["positive_size_groups"].lt(20)
    ] = "partial"
    expected.loc[
        delivery_day & delivery_check["positive_size_groups"].eq(20)
    ] = "complete"
    if not expected.eq(delivery_check["footwear_delivery_status"]).all():
        raise ValueError(
            "store_daily_ops.csv: Footwear delivery status disagrees with daily records."
        )
    if delivery_check.loc[~delivery_day, "delivery_units"].ne(0).any():
        raise ValueError(
            "footwear_daily_inventory_sales.csv: deliveries occur outside Tue/Fri."
        )
    return delivery_check


def collect_data_evidence() -> str:
    weekly = _read_csv("store_weekly_sales.csv", WEEKLY_COLUMNS, 64)
    promos = _read_csv("promo_calendar.csv", PROMO_COLUMNS, 3)
    feedback = _read_csv("store_feedback.csv", FEEDBACK_COLUMNS, 5)
    daily = _read_csv(
        "footwear_daily_inventory_sales.csv", DAILY_COLUMNS, 2240
    )
    ops = _read_csv("store_daily_ops.csv", OPS_COLUMNS, 112)

    daily = _validate_dates(daily, "footwear_daily_inventory_sales.csv")
    ops = _validate_dates(ops, "store_daily_ops.csv")

    weekly_keys = ["week", "store_id", "category"]
    categories = ["Apparel", "Footwear", "Home", "Kitchen"]
    expected_weekly_keys = {
        (week, store_id, category)
        for week in WEEKS
        for store_id in STORES
        for category in categories
    }
    actual_weekly_keys = set(
        zip(weekly["week"], weekly["store_id"], weekly["category"])
    )
    if (
        weekly.duplicated(weekly_keys).any()
        or actual_weekly_keys != expected_weekly_keys
    ):
        raise ValueError(
            "store_weekly_sales.csv: require one row per week, store, and category."
        )
    numeric_weekly = weekly[
        ["net_sales_usd", "sales_target_usd", "units_sold", "gross_margin_pct"]
    ].apply(pd.to_numeric, errors="coerce")
    if (
        numeric_weekly.isna().any().any()
        or not np.isfinite(numeric_weekly.to_numpy(dtype=float)).all()
        or numeric_weekly["sales_target_usd"].le(0).any()
        or numeric_weekly["net_sales_usd"].le(0).any()
        or numeric_weekly["units_sold"].le(0).any()
        or not numeric_weekly["gross_margin_pct"].between(-100, 100).all()
    ):
        raise ValueError(
            "store_weekly_sales.csv: weekly metrics must be numeric, with "
            "positive sales, targets, and units."
        )

    for frame, name in (
        (weekly, "store_weekly_sales.csv"),
        (daily, "footwear_daily_inventory_sales.csv"),
        (ops, "store_daily_ops.csv"),
    ):
        unknown_stores = ~frame["store_id"].isin(STORES)
        if unknown_stores.any():
            raise ValueError(f"{name}: unknown store ID.")
        if not frame.apply(
            lambda row: STORES[row["store_id"]] == row["store_name"], axis=1
        ).all():
            raise ValueError(f"{name}: store names disagree with store IDs.")

    if not daily["style_id"].isin(STYLES).all():
        raise ValueError("footwear_daily_inventory_sales.csv: unknown style ID.")
    if not daily.apply(
        lambda row: STYLES[row["style_id"]] == row["style_name"], axis=1
    ).all():
        raise ValueError(
            "footwear_daily_inventory_sales.csv: style names disagree with style IDs."
        )
    if not daily["size_group"].isin(SIZE_GROUPS).all():
        raise ValueError("footwear_daily_inventory_sales.csv: unknown size group.")

    daily_keys = ["date", "store_id", "style_id", "size_group"]
    if daily.duplicated(daily_keys).any():
        raise ValueError(
            "footwear_daily_inventory_sales.csv: duplicate style-size-day record."
        )
    if ops.duplicated(["date", "store_id"]).any():
        raise ValueError("store_daily_ops.csv: duplicate store-day record.")
    expected_daily_keys = 4 * 28 * 5 * 4
    expected_ops_keys = 4 * 28
    if daily.shape[0] != expected_daily_keys or ops.shape[0] != expected_ops_keys:
        raise ValueError("Daily files do not cover every expected store and date.")
    if daily.groupby(["store_id", "date"]).size().ne(20).any():
        raise ValueError(
            "footwear_daily_inventory_sales.csv: each store-day must have 20 style-size rows."
        )
    if daily.groupby(["store_id", "date", "style_id"]).size().ne(4).any():
        raise ValueError(
            "footwear_daily_inventory_sales.csv: each style-day must have four size groups."
        )

    numeric_daily = daily[
        ["opening_stock", "delivery_units", "units_sold", "net_sales_usd"]
    ]
    if not numeric_daily.mod(1).eq(0).all().all():
        raise ValueError(
            "footwear_daily_inventory_sales.csv: inventory, units, and sales must be integers."
        )
    if (
        daily["opening_stock"].lt(0).any()
        or daily["delivery_units"].lt(0).any()
        or daily["units_sold"].lt(0).any()
        or daily["net_sales_usd"].lt(0).any()
        or daily["units_sold"].gt(daily["opening_stock"]).any()
    ):
        raise ValueError(
            "footwear_daily_inventory_sales.csv: invalid stock or sales quantity."
        )
    if ops["store_foot_traffic"].le(0).any() or not ops[
        "store_foot_traffic"
    ].mod(1).eq(0).all():
        raise ValueError("store_daily_ops.csv: traffic must be positive integers.")
    if ops["footwear_dept_lead"].str.strip().eq("").any():
        raise ValueError("store_daily_ops.csv: department lead is missing.")

    ordered = daily.sort_values(
        ["store_id", "style_id", "size_group", "parsed_date"]
    ).copy()
    ledger_keys = ["store_id", "style_id", "size_group"]
    previous = ordered.groupby(ledger_keys)[
        ["opening_stock", "units_sold"]
    ].shift(1)
    has_previous = previous["opening_stock"].notna()
    expected_opening = (
        previous["opening_stock"]
        - previous["units_sold"]
        + ordered["delivery_units"]
    )
    if (
        ordered.loc[has_previous, "opening_stock"].ne(
            expected_opening.loc[has_previous]
        )
    ).any():
        raise ValueError(
            "footwear_daily_inventory_sales.csv: daily inventory ledger is inconsistent."
        )
    daily_totals = (
        daily.groupby(["store_id", "date"], as_index=False)
        .agg(units_sold=("units_sold", "sum"))
    )
    if daily_totals["units_sold"].le(0).any():
        raise ValueError(
            "footwear_daily_inventory_sales.csv: no store-day can have zero Footwear units."
        )
    core = daily["size_group"].isin(["US 7-8", "US 9-10"])
    if daily.loc[core, "opening_stock"].eq(0).any():
        raise ValueError(
            "footwear_daily_inventory_sales.csv: core size groups must remain in stock."
        )

    daily_weekly = (
        daily.groupby(["week", "store_id"], as_index=False)
        .agg(units_sold=("units_sold", "sum"), net_sales_usd=("net_sales_usd", "sum"))
    )
    source_footwear = weekly.loc[weekly["category"].eq("Footwear")][
        ["week", "store_id", "units_sold", "net_sales_usd"]
    ]
    tied = daily_weekly.merge(
        source_footwear,
        on=["week", "store_id"],
        how="inner",
        suffixes=("_daily", "_weekly"),
        validate="one_to_one",
    )
    if tied.shape[0] != 16:
        raise ValueError("Daily records must match all 16 weekly Footwear rows.")
    if (
        tied["units_sold_daily"].ne(tied["units_sold_weekly"]).any()
        or tied["net_sales_usd_daily"].ne(tied["net_sales_usd_weekly"]).any()
    ):
        raise ValueError(
            "footwear_daily_inventory_sales.csv: units or sales do not tie to the weekly source."
        )

    delivery_check = _validate_delivery_status(daily, ops)
    riverside_events = (
        delivery_check.loc[
            delivery_check["store_id"].eq("S103")
            & delivery_check["week"].isin(WEEKS)
            & delivery_check["date"].isin(
                [
                    "2025-05-06",
                    "2025-05-09",
                    "2025-05-13",
                    "2025-05-16",
                    "2025-05-20",
                    "2025-05-23",
                    "2025-05-27",
                    "2025-05-30",
                ]
            )
        ]
        .sort_values("date")
    )
    expected_events = {
        "2025-05-06": "complete",
        "2025-05-09": "complete",
        "2025-05-13": "partial",
        "2025-05-16": "missed",
        "2025-05-20": "complete",
        "2025-05-23": "partial",
        "2025-05-27": "missed",
        "2025-05-30": "partial",
    }
    observed_events = dict(
        zip(
            riverside_events["date"],
            riverside_events["footwear_delivery_status"],
        )
    )
    if observed_events != expected_events:
        raise ValueError("Riverside Footwear delivery records failed validation.")

    tail = daily.loc[daily["size_group"].isin(TAIL_SIZE_GROUPS)].copy()
    stockout_by_week_store = (
        tail.assign(stockout=tail["opening_stock"].eq(0))
        .groupby(["week", "store_id", "store_name"], as_index=False)
        .agg(stockout_rows=("stockout", "sum"), records=("stockout", "size"))
    )
    stockout_by_week_store["tail_stockout_share_pct"] = (
        100
        * stockout_by_week_store["stockout_rows"]
        / stockout_by_week_store["records"]
    ).round(4)
    peer_stockouts = stockout_by_week_store.loc[
        stockout_by_week_store["store_id"].ne("S103"), "stockout_rows"
    ]
    if peer_stockouts.ne(0).any():
        raise ValueError("Peer stores must not have large/wide opening stockouts.")
    if (
        stockout_by_week_store.loc[
            stockout_by_week_store["store_id"].eq("S103")
            & stockout_by_week_store["week"].eq("2025-W19"),
            "stockout_rows",
        ].ne(0).any()
    ):
        raise ValueError("Riverside W19 must not contain large/wide stockouts.")

    daily_day = (
        daily.groupby(["store_id", "date", "week"], as_index=False)
        .agg(units_sold=("units_sold", "sum"), net_sales_usd=("net_sales_usd", "sum"))
        .merge(ops, on=["store_id", "date", "week"], how="left", validate="one_to_one")
    )
    daily_day["weekday"] = pd.to_datetime(
        daily_day["date"], format="%Y-%m-%d"
    ).dt.day_name()
    first_dl03 = ops.loc[
        ops["store_id"].eq("S103")
        & ops["footwear_dept_lead"].eq("DL-03"),
        "date",
    ].min()
    if first_dl03 != "2025-05-16":
        raise ValueError(
            "store_daily_ops.csv: DL-03 must start on Friday 2025-05-16."
        )
    tue_thu = daily_day.loc[
        daily_day["weekday"].isin(["Tuesday", "Wednesday", "Thursday"])
        & daily_day["store_id"].eq("S103")
    ]
    w19_tue_thu = tue_thu.loc[
        tue_thu["week"].eq("2025-W19"), "units_sold"
    ].mean()
    w20_tue_thu = tue_thu.loc[
        tue_thu["week"].eq("2025-W20"), "units_sold"
    ].mean()
    if w20_tue_thu > 0.8 * w19_tue_thu:
        raise ValueError(
            "Riverside W20 Tue-Thu average units must be at least 20% below W19."
        )

    tail_day = (
        tail.assign(stockout=tail["opening_stock"].eq(0))
        .groupby(["store_id", "date"], as_index=False)
        .agg(tail_stockout_rows=("stockout", "sum"))
    )
    daily_day = daily_day.merge(
        tail_day, on=["store_id", "date"], how="left", validate="one_to_one"
    )
    daily_day["stock_condition"] = daily_day["tail_stockout_rows"].gt(0).map(
        {True: "broken_size_run", False: "healthy"}
    )
    daily_day["pairs_per_1000_visitors"] = (
        1000 * daily_day["units_sold"] / daily_day["store_foot_traffic"]
    )

    stock_condition = (
        daily_day.loc[daily_day["store_id"].eq("S103")]
        .groupby("stock_condition", as_index=False)
        .agg(
            days=("date", "size"),
            average_units_sold=("units_sold", "mean"),
            average_net_sales_usd=("net_sales_usd", "mean"),
            average_pairs_per_1000_visitors=("pairs_per_1000_visitors", "mean"),
        )
    )
    stock_condition[["average_units_sold", "average_net_sales_usd"]] = (
        stock_condition[["average_units_sold", "average_net_sales_usd"]].round(2)
    )
    stock_condition["average_pairs_per_1000_visitors"] = stock_condition[
        "average_pairs_per_1000_visitors"
    ].round(2)

    visitor_by_week = (
        daily_day.groupby(["store_id", "week"], as_index=False)
        .agg(
            units_sold=("units_sold", "sum"),
            store_foot_traffic=("store_foot_traffic", "sum"),
        )
    )
    visitor_by_week["pairs_per_1000_visitors"] = (
        1000
        * visitor_by_week["units_sold"]
        / visitor_by_week["store_foot_traffic"]
    ).round(2)

    lead_comparison = (
        daily_day.loc[daily_day["store_id"].eq("S103")]
        .groupby(["footwear_dept_lead", "stock_condition"], as_index=False)
        .agg(
            days=("date", "size"),
            average_units_sold=("units_sold", "mean"),
            average_net_sales_usd=("net_sales_usd", "mean"),
            average_pairs_per_1000_visitors=("pairs_per_1000_visitors", "mean"),
        )
    )
    lead_comparison[
        [
            "average_units_sold",
            "average_net_sales_usd",
            "average_pairs_per_1000_visitors",
        ]
    ] = lead_comparison[
        [
            "average_units_sold",
            "average_net_sales_usd",
            "average_pairs_per_1000_visitors",
        ]
    ].round(2)

    riverside_weekly = weekly.loc[
        weekly["store_id"].eq("S103") & weekly["category"].eq("Footwear")
    ].copy()
    riverside_weekly["target_attainment_pct"] = (
        100
        * riverside_weekly["net_sales_usd"]
        / riverside_weekly["sales_target_usd"]
    ).round(2)
    riverside_weekly["average_selling_price_usd"] = (
        riverside_weekly["net_sales_usd"] / riverside_weekly["units_sold"]
    ).round(2)

    riverside_categories = weekly.loc[weekly["store_id"].eq("S103")].copy()
    riverside_store_total = (
        riverside_categories.groupby("week", as_index=False)
        .agg(
            net_sales_usd=("net_sales_usd", "sum"),
            sales_target_usd=("sales_target_usd", "sum"),
            units_sold=("units_sold", "sum"),
        )
    )
    riverside_store_total["target_attainment_pct"] = (
        100
        * riverside_store_total["net_sales_usd"]
        / riverside_store_total["sales_target_usd"]
    ).round(2)

    w20 = riverside_weekly.loc[
        riverside_weekly["week"].eq("2025-W20")
    ].iloc[0]
    w21 = riverside_weekly.loc[
        riverside_weekly["week"].eq("2025-W21")
    ].iloc[0]
    w19 = riverside_weekly.loc[
        riverside_weekly["week"].eq("2025-W19")
    ].iloc[0]
    w22 = riverside_weekly.loc[
        riverside_weekly["week"].eq("2025-W22")
    ].iloc[0]
    sales_rebound = float(w21["net_sales_usd"] - w20["net_sales_usd"])
    w20_asp = float(w20["net_sales_usd"] / w20["units_sold"])
    unit_contribution = float((w21["units_sold"] - w20["units_sold"]) * w20_asp)
    price_mix_contribution = sales_rebound - unit_contribution
    w21_rebound = {
        "sales_rebound_usd": round(sales_rebound, 2),
        "additional_units": int(w21["units_sold"] - w20["units_sold"]),
        "units_share_of_rebound_pct": round(
            100 * unit_contribution / sales_rebound, 2
        ),
        "units_contribution_usd_at_w20_asp": round(unit_contribution, 2),
        "price_mix_share_of_rebound_pct": round(
            100 * price_mix_contribution / sales_rebound, 2
        ),
        "price_mix_contribution_usd": round(price_mix_contribution, 2),
        "w20_asp_usd": round(w20_asp, 2),
        "w21_asp_usd": round(
            float(w21["net_sales_usd"] / w21["units_sold"]), 2
        ),
    }

    peer_weekly = weekly.loc[
        weekly["category"].eq("Footwear")
        & weekly["store_id"].isin(["S101", "S102", "S104"])
    ].copy()
    peer_weekly["target_attainment_pct"] = (
        100 * peer_weekly["net_sales_usd"] / peer_weekly["sales_target_usd"]
    ).round(2)
    peer_weekly["average_selling_price_usd"] = (
        peer_weekly["net_sales_usd"] / peer_weekly["units_sold"]
    ).round(2)
    peer_four_week = (
        peer_weekly.groupby(["store_id", "store_name", "region"], as_index=False)
        .agg(net_sales_usd=("net_sales_usd", "sum"), sales_target_usd=("sales_target_usd", "sum"))
    )
    peer_four_week["target_attainment_pct"] = (
        100 * peer_four_week["net_sales_usd"] / peer_four_week["sales_target_usd"]
    ).round(2)

    riverside_w20_units = (
        daily.loc[
            daily["store_id"].eq("S103")
            & daily["week"].isin(["2025-W19", "2025-W20"])
        ]
        .assign(
            size_band=daily["size_group"]
            .isin(TAIL_SIZE_GROUPS)
            .map({True: "large_wide", False: "core"})
        )
        .groupby(["size_band", "week"], as_index=False)
        .agg(units_sold=("units_sold", "sum"))
        .pivot(index="size_band", columns="week", values="units_sold")
        .reset_index()
    )
    riverside_w20_units["change_w20_vs_w19"] = (
        riverside_w20_units["2025-W20"] - riverside_w20_units["2025-W19"]
    )
    riverside_w20_units = riverside_w20_units.rename(
        columns={
            "2025-W19": "w19_units_sold",
            "2025-W20": "w20_units_sold",
        }
    )

    riverside_days = (
        daily_day.loc[daily_day["store_id"].eq("S103")]
        [
            [
                "date",
                "week",
                "units_sold",
                "net_sales_usd",
                "tail_stockout_rows",
                "pairs_per_1000_visitors",
            ]
        ]
        .sort_values("date")
        .copy()
    )
    riverside_days["day_before_date"] = riverside_days["date"].shift(1)
    riverside_days["day_before_units_sold"] = (
        riverside_days["units_sold"].shift(1)
    )
    riverside_days["day_before_net_sales_usd"] = (
        riverside_days["net_sales_usd"].shift(1)
    )
    riverside_days["day_before_tail_stockout_rows"] = (
        riverside_days["tail_stockout_rows"].shift(1)
    )
    riverside_days["day_before_pairs_per_1000_visitors"] = (
        riverside_days["pairs_per_1000_visitors"].shift(1)
    )
    riverside_delivery_timeline = (
        delivery_check.loc[
            delivery_check["store_id"].eq("S103")
            & delivery_check["footwear_delivery_status"].ne("none_due")
        ][
            [
                "date",
                "week",
                "footwear_delivery_status",
                "delivery_units",
                "positive_size_groups",
            ]
        ]
        .merge(
            riverside_days,
            on=["date", "week"],
            how="left",
            validate="one_to_one",
        )
        .sort_values("date")
    )
    riverside_delivery_timeline[
        "day_before_units_sold"
    ] = riverside_delivery_timeline["day_before_units_sold"].astype(int)
    riverside_delivery_timeline[
        "day_before_net_sales_usd"
    ] = riverside_delivery_timeline["day_before_net_sales_usd"].astype(int)
    riverside_delivery_timeline[
        "day_before_tail_stockout_rows"
    ] = riverside_delivery_timeline[
        "day_before_tail_stockout_rows"
    ].astype(int)
    riverside_delivery_timeline["pairs_per_1000_visitors"] = (
        riverside_delivery_timeline["pairs_per_1000_visitors"].round(2)
    )
    riverside_delivery_timeline[
        "day_before_pairs_per_1000_visitors"
    ] = riverside_delivery_timeline[
        "day_before_pairs_per_1000_visitors"
    ].round(2)

    harbor_w21 = peer_weekly.loc[
        peer_weekly["store_id"].eq("S101")
        & peer_weekly["week"].eq("2025-W21")
    ].iloc[0]
    riverside_feedback_weeks = sorted(
        feedback.loc[
            feedback["store_id"].eq("S103")
            & feedback["category"].eq("Footwear"),
            "week",
        ].tolist()
    )

    evidence = {
        "scope": (
            "Juniper Lane Retail; Riverside store S103 Footwear; "
            "2025-W19 through 2025-W22; approved internal analysis evidence"
        ),
        "sources": [
            "data/store_weekly_sales.csv",
            "data/promo_calendar.csv",
            "data/store_feedback.csv",
            "data/footwear_daily_inventory_sales.csv",
            "data/store_daily_ops.csv",
        ],
        "row_counts": {
            "store_weekly_sales.csv": int(weekly.shape[0]),
            "promo_calendar.csv": int(promos.shape[0]),
            "store_feedback.csv": int(feedback.shape[0]),
            "footwear_daily_inventory_sales.csv": int(daily.shape[0]),
            "store_daily_ops.csv": int(ops.shape[0]),
            "total": int(
                weekly.shape[0]
                + promos.shape[0]
                + feedback.shape[0]
                + daily.shape[0]
                + ops.shape[0]
            ),
        },
        "riverside_weekly_footwear": _records(
            riverside_weekly[
                [
                    "week",
                    "region",
                    "net_sales_usd",
                    "sales_target_usd",
                    "target_attainment_pct",
                    "units_sold",
                    "average_selling_price_usd",
                    "gross_margin_pct",
                    "promo_active",
                ]
            ]
        ),
        "w21_rebound_decomposition": w21_rebound,
        "riverside_weekly_by_category": _records(
            riverside_categories[
                [
                    "week",
                    "category",
                    "net_sales_usd",
                    "sales_target_usd",
                    "units_sold",
                    "gross_margin_pct",
                ]
            ]
        ),
        "riverside_store_totals": _records(riverside_store_total),
        "peer_weekly_footwear": _records(
            peer_weekly[
                [
                    "week",
                    "store_id",
                    "store_name",
                    "region",
                    "net_sales_usd",
                    "sales_target_usd",
                    "target_attainment_pct",
                    "units_sold",
                    "average_selling_price_usd",
                    "gross_margin_pct",
                    "promo_active",
                ]
            ]
        ),
        "peer_four_week_target_attainment": _records(peer_four_week),
        "riverside_w20_units_by_size_band": _records(riverside_w20_units),
        "tail_stockout_by_week_and_store": _records(stockout_by_week_store),
        "riverside_stock_condition_comparison": _records(stock_condition),
        "riverside_pairs_per_1000_visitors": _records(
            visitor_by_week.loc[visitor_by_week["store_id"].eq("S103")]
        ),
        "riverside_footwear_delivery_timeline": _records(
            riverside_delivery_timeline
        ),
        "riverside_lead_timeline_and_matched_stock": _records(lead_comparison),
        "dl03_first_shift": first_dl03,
        "w20_tue_thu_vs_w19_tue_thu_units": {
            "w19_daily_average": round(float(w19_tue_thu), 2),
            "w20_daily_average": round(float(w20_tue_thu), 2),
            "change_pct": round(
                100 * (w20_tue_thu / w19_tue_thu - 1), 2
            ),
        },
        "promo_context": _records(promos),
        "store_feedback": _records(feedback),
        "known_unexplained_signals": [
            _price_change_signal(w20, w21),
            {
                "signal": (
                    "Riverside Footwear gross margin changed "
                    f"{w19['gross_margin_pct']:.1f}% to "
                    f"{w22['gross_margin_pct']:.1f}%"
                ),
                "interpretation": (
                    "The files lack unit cost, freight/expedite, shrink, and "
                    "SKU-mix data needed to explain the margin bridge."
                ),
            },
            {
                "signal": (
                    "Harbor Central W21 Footwear attained "
                    f"{harbor_w21['target_attainment_pct']:.1f}% with "
                    f"promo_active={harbor_w21['promo_active']}"
                ),
                "interpretation": (
                    "Use the actual promotion flag and peer context; do not infer "
                    "that promotion coverage alone determines performance."
                ),
            },
            {
                "signal": (
                    "Riverside Footwear size feedback is recorded in "
                    + ", ".join(riverside_feedback_weeks)
                ),
                "interpretation": (
                    "The feedback timing limits how far it can explain earlier "
                    "weeks; it supports checking size availability but is not "
                    "proof of cause."
                ),
            },
        ],
        "evidence_boundaries": [
            "No style-by-size-group lost-sale or shopper-basket data.",
            "No physical cycle count to compare shelf/backroom stock with the ledger.",
            "No distribution-centre picking manifest to explain partial or missed trucks.",
            "No markdown, cost, freight, expedite, shrink, or SKU-mix detail.",
            "Observational comparisons are not controlled experiments and cannot prove cause.",
        ],
    }
    return json.dumps(evidence, allow_nan=False)


@tool
def analyze_data() -> str:
    """Validate and calculate evidence from all five supplied retail CSV files."""
    return collect_data_evidence()


def create_data_agent(client: FoundryChatClient) -> Agent:
    return Agent(
        client,
        name="DataAnalysisAgent",
        tools=[analyze_data],
        default_options={"tool_choice": "required"},
        instructions=(
            "Call analyze_data once before answering. Use only its evidence for Juniper "
            "Lane Retail's Riverside S103 Footwear problem in 2025-W19 through W22. "
            "Preserve the exact weekly net sales, target attainment, units, average "
            "selling price, and gross margin. Explain the volume-led W20 drop and "
            "decompose the W21 dollar rebound into additional units and the remaining "
            "average-price/mix change. When using stockout share, state the numerator "
            "and denominator (for example, 47 of 70 large/wide style-size slots). "
            "Assess availability, Tue/Fri delivery events, promo coverage, W21 "
            "price/mix, DL-03, and store traffic, with supporting and counter evidence. "
            "Use the delivery timeline's day-before and delivery-day units, sales, and "
            "stockout counts for within-week contrasts. Compare Riverside with "
            "same-region Hillcrest and Metro North peers, including their region and "
            "target attainment, without treating them as controlled experiments. "
            "State what DL-03's timeline and matched-stock comparison can and cannot "
            "show. Preserve every known unexplained signal and evidence gap. Cite "
            "filenames and columns for each finding. Do not blame a person or claim a "
            "confirmed root cause."
        ),
    )
