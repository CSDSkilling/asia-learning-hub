# Store Sales Root-Cause Agent Data Dictionary

This demo uses five CSV files and two past store reviews. All records are
fictitious training data. The three `store_*` summary files are unchanged
copies from the Juniper Lane
[Weekly Store Performance & Promotion Review](../../Copilot/Weekly%20Store%20Performance%20%26%20Promotion%20Review/README.md)
Copilot scenario. The two daily files and both past reviews are new additions
for the Foundry investigation.

## Plain-language glossary

| Plain-language label | Technical field or term | Meaning in this demo |
|---|---|---|
| Large and wide Footwear sizes | `US 11-12`, `Wide (10W-12W)` | The two size groups expected to sell fewer units than core groups, but enough to expose a size-curve shortage |
| Broken size run | `opening_stock == 0` for one or more style-size-group rows | A shopper cannot buy an affected style in that size even when other Footwear stock exists |
| Core size availability | `US 7-8`, `US 9-10` | The two core groups kept in stock throughout the synthetic daily ledger |
| Footwear truck | `footwear_delivery_status` | The delivery check for Footwear only, so a different department's delayed truck is not mixed into the same status |
| Pairs sold per 1,000 store visitors | `SUM(units_sold) / SUM(store_foot_traffic) * 1000` | A plain retail conversion signal; it is not the share of baskets containing Footwear |
| Average selling price | `net_sales_usd / units_sold` | Realized net Footwear sales divided by pairs sold; it can move with price, discount, or product mix |
| Footwear department lead | `footwear_dept_lead` | The staff member assigned to the Footwear department for that store-day |
| Partial delivery | `footwear_delivery_status = partial` | A Tue/Fri Footwear delivery where at least one, but not all 20, style-size-group rows received units; the files do not define an expected order quantity, so partial does not by itself mean a truck was short against an order |
| Missed delivery | `footwear_delivery_status = missed` | A scheduled Tue/Fri Footwear delivery whose 20 style-size-group rows receive zero units |
| No delivery due | `footwear_delivery_status = none_due` | A Mon, Wed, Thu, Sat, or Sun when no Footwear replenishment is scheduled |
| Evidence strength | `Data supports`, `Partial or mixed`, `Not supported as primary cause` | Plain labels used in the report instead of statistical confidence or probability |
| Past store review | One of the two `knowledge/*.md` files | A fictional earlier incident used to suggest checks, not to prove today's cause |

`US 11` is used only as a fictional US Footwear size-group label; it is
approximately 29 cm in length in the localized presenter notes, but local
brand conversion can vary.

## `store_weekly_sales.csv`

An unchanged copy of the Copilot case's 64-row weekly summary: one row per
week, store, and category. It covers four stores (`S101`-`S104`), four
categories, and four reporting weeks (`2025-W19` through `2025-W22`).

| Column | Type | Meaning |
|---|---|---|
| `week` | Text | Reporting week in ISO format |
| `store_id` | Text | Stable fictional store ID |
| `store_name` | Text | Harbor Central, Pine Street, Riverside, or Hillcrest |
| `region` | Text | Metro North or Coastal East |
| `category` | Text | Apparel, Footwear, Home, or Kitchen |
| `net_sales_usd` | Integer, USD | Weekly net sales for the store-category |
| `sales_target_usd` | Integer, USD | Weekly target for the store-category |
| `units_sold` | Integer | Weekly unit count for the store-category |
| `gross_margin_pct` | Number, % | Supplied gross-margin percentage; underlying cost and mix detail is not included |
| `promo_active` | Yes / No | Whether a promotion is marked active for that row |

The daily Footwear data must reconcile exactly to the 16 `category =
Footwear` rows. It must not be compared as if daily totals were a full store
transaction census; the other three categories remain weekly-only evidence.

## `promo_calendar.csv`

An unchanged three-row promotion calendar.

| Column | Type | Meaning |
|---|---|---|
| `promo_id` | Text | Promotion ID |
| `promo_name` | Text | Public demo name |
| `category` | Text | Merchandise category |
| `start_week` | Text | Inclusive start week |
| `end_week` | Text | Inclusive end week |
| `discount_pct` | Number, % | Planned discount |
| `stores` | Text | `Metro North` or `All stores` in this sample |
| `budget_usd` | Integer, USD | Fictional budget |
| `status` | Text | Active or planned |

`PR-2506-02 Footwear Refresh` is active for Metro North from `2025-W19`
through `2025-W24`. Its coverage does not extend to Coastal East stores
Riverside or Hillcrest.

## `store_feedback.csv`

An unchanged five-row log of short manager comments.

| Column | Type | Meaning |
|---|---|---|
| `week` | Text | Week when the comment was recorded |
| `store_id` | Text | Store ID |
| `store_name` | Text | Store display name |
| `category` | Text | Category discussed |
| `feedback` | Text | Store-floor report |

Comments are observations, not measurements of cause. The Riverside size
feedback appears in W22, so it does not itself prove the reason for W20 or
W21.

## `footwear_daily_inventory_sales.csv`

New synthetic daily ledger with **2,240 rows and 11 columns**: 4 stores x 28
days (`2025-05-05` to `2025-06-01`) x 5 Footwear styles x 4 size groups.
One row represents one store, date, style, and size group.

| Column | Type / unit | Meaning | Key or relationship |
|---|---|---|---|
| `week` | Text | ISO week matching the date | Joins to `store_weekly_sales.csv` |
| `date` | Date, `YYYY-MM-DD` | Business date | Part of the daily key |
| `store_id` | Text | Store ID | Joins to weekly and operations files |
| `store_name` | Text | Store display name | Must agree with `store_id` |
| `style_id` | Text | One of `FW-101`-`FW-105` | Part of the daily key |
| `style_name` | Text | Everyday Trainer, Canvas Sneaker, Trail Runner, Commuter Loafer, or Weather Boot | Must agree with `style_id` |
| `size_group` | Text | `US 7-8`, `US 9-10`, `US 11-12`, or `Wide (10W-12W)` | Part of the daily key |
| `opening_stock` | Integer pairs | Stock at opening, before that day's Footwear sale | Ledger balance |
| `delivery_units` | Integer pairs | Footwear units received before selling on the date | Zero unless Tue/Fri in the planned cadence |
| `units_sold` | Integer pairs | Footwear pairs sold on the date | Cannot exceed `opening_stock` |
| `net_sales_usd` | Integer USD | Daily net sales for that style and size group | Weekly sums tie to the source report |

### Daily inventory equation

For every store-style-size-group series:

```text
opening_stock[t] =
    opening_stock[t-1] - units_sold[t-1] + delivery_units[t]
```

All balances and sales quantities are nonnegative. Every store-day has at
least one pair sold, and the core `US 7-8` and `US 9-10` groups remain in
stock. `opening_stock == 0` in a large or wide group is the demo's broken
size-run signal.

The report's weekly large/wide stockout share uses **70 opening slots**:
5 Footwear styles x 2 large/wide groups (`US 11-12` and
`Wide (10W-12W)`) x 7 days. Riverside W20's 67.1429% is exactly 47 of 70
slots opening with zero pairs. This is a ledger availability measure, not a
share of unmet shopper demand.

### Size curve and delivery design

The Riverside demand curve is intentionally skewed toward larger and wide
sizes (about 20% / 40% / 22% / 18% across the four groups). This is a teaching
assumption, not a published retail benchmark. Daily demand has a mild
Friday-Sunday uplift rather than repeated, identical days.

Riverside's scheduled Footwear trucks follow a simple story:

| Week | Tuesday | Friday |
|---|---|---|
| 2025-W19 | Complete | Complete |
| 2025-W20 | Partial | Missed |
| 2025-W21 | Complete | Partial |
| 2025-W22 | Missed | Partial |

The peer stores have no large/wide stockout. One or two benign partial trucks
can occur at a peer store without producing a broken size run.

## `store_daily_ops.csv`

New synthetic store-operations file with **112 rows and 7 columns**: 4 stores
x 28 days. One row represents one store-day.

| Column | Type / unit | Meaning | Relationship |
|---|---|---|---|
| `week` | Text | ISO week | Joins to the weekly source |
| `date` | Date, `YYYY-MM-DD` | Store business date | Joins to the daily inventory file |
| `store_id` | Text | Store ID | Joins to all files |
| `store_name` | Text | Store display name | Must agree with `store_id` |
| `footwear_delivery_status` | Text | `none_due`, `complete`, `partial`, or `missed` | Derived and checked against all 20 style-size rows for the store-day |
| `store_foot_traffic` | Integer visitors | Daily door-counter visits | Denominator for pairs sold per 1,000 visitors |
| `footwear_dept_lead` | Text | Shift lead for the Footwear department | Observational staff assignment, not a performance score |

`footwear_delivery_status` means the Footwear truck only. The Hillcrest W22
store feedback about a delayed water-bottle restock belongs to Kitchen and
does not conflict with this field.

For Riverside, `DL-03` starts on Friday 2025-W20 (`2025-05-16`) after the
Tue-Thu part of the decline is already visible. `DL-01`, `DL-02`, and `DL-03`
continue across mixed healthy and broken-size-run conditions in later weeks.
The analysis reports day counts (`n`) so matched-stock comparisons are not
presented as a conclusion from a tiny, unnamed sample.

## Validation results

The preflight tool in `source/agents/data_analysis_agent.py` validates the
following facts before the model is called:

### File and key checks

- 2,424 total CSV rows:
  - 64 weekly sales
  - 3 promotion rows
  - 5 feedback rows
  - 2,240 daily inventory and sales rows
  - 112 daily operations rows
- 28 exact dates from 2025-05-05 to 2025-06-01, with correct
  `2025-W19`-`2025-W22` labels.
- Exactly one weekly sales row for every expected week, store, and category.
  Weekly sales targets, net sales, and units must be positive numbers, and
  gross margin must be a finite percentage.
- Exactly 4 stores, 5 styles, 4 size groups, and 20 style-size-group rows for
  every store-day.
- No missing values, duplicate daily keys, unknown IDs, disagreeing names, or
  invalid integer balances.
- No negative stock, no sale above opening stock, no zero-sales store-day, and
  no opening stockout in a core size group.
- Deliveries occur only on Tuesday and Friday, and the operations status ties
  exactly to the 20 corresponding inventory rows.
- The Riverside delivery status sequence matches the expected W19-W22
  sequence,
  and `DL-03`'s first shift is 2025-05-16.
- Riverside W20 Tue-Thu daily pairs average 102.67 versus 161.33 in W19
  (-36.36%).
- Riverside large/wide opening-stockout share is 0.0% in W19, 67.1429% in
  W20, 32.8571% in W21, and 70.0% in W22. Peer stores have 0.0%.
- `DL-03` has 7 Riverside shifts: 6 on broken-size-run days and 1 on a healthy
  day. This count is included in the tool output rather than being hidden
  behind a staffing conclusion.

### Exact weekly reconciliation

The 2,240 daily rows reconcile exactly to the 16 Footwear rows in
`store_weekly_sales.csv`. Riverside's required results are:

| Week | Units | Net sales | Average selling price | Target attainment | Gross margin |
|---|---:|---:|---:|---:|---:|
| 2025-W19 | 1,234 | `$51,862` | `$42.03` | 96.0% | 45.8% |
| 2025-W20 | 860 | `$36,161` | `$42.05` | 67.0% | 45.6% |
| 2025-W21 | 922 | `$42,438` | `$46.03` | 78.6% | 43.2% |
| 2025-W22 | 840 | `$35,309` | `$42.03` | 65.4% | 38.5% |

The W20-W21 dollar rebound is `$6,277`. The 62 extra pairs explain about
`$2,607` (42%) at W20's average selling price; about `$3,670` (58%) remains a
price or mix question. The calculation uses actual integers, not rounded
display values.

### Evidence constraints

The synthetic data supports an investigation, not a confirmed root cause:

- It records opening inventory, but has no physical shelf or backroom count.
- It records deliveries, but has no distribution-centre pick and dispatch
  manifest.
- It records sales, but has no size-specific lost-sale or shopper-basket log.
- It records Footwear margin, but has no unit-cost, freight, expedite, shrink,
  markdown, or SKU-mix bridge.
- It records department leads and traffic, but the assignments and store
  observations are not controlled experiments.
- Past review similarity cannot fill any of these missing current facts.

## Knowledge documents

| Document | Scope | Evidence role |
|---|---|---|
| [review_2024_size_curve_allocation.md](knowledge/review_2024_size_curve_allocation.md) | 2024 Coastal East Footwear | Relevant historical size-allocation mechanism to guide checks, not proof |
| [review_2024_promo_display_mismatch.md](knowledge/review_2024_promo_display_mismatch.md) | 2024 Metro North Apparel | Non-matching active-promotion and POS-display mechanism that limits a simple promotion-only conclusion |

Both documents use the same six sections: Summary, Symptom, Investigation,
Root cause, Corrective action, and Lessons.
