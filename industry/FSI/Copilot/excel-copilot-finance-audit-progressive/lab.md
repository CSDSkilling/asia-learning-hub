**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/lab.md) · [繁體中文](./locales/zh-TW/lab.md) · [日本語](./locales/ja/lab.md) · [한국어](./locales/ko/lab.md)

[Overview](./README.md) · **Lab guide** · [Prompt pack](./prompt-pack.md) · [Instructor guide](./instructor-guide.md)

# Progressive Excel Copilot finance audit lab

| Lab detail | Value |
| --- | --- |
| Duration | **60 minutes** for the main path |
| Main workbook | [Download 04_Audit_Analytics.xlsx](./data-files/04_Audit_Analytics.xlsx) — use this **one workbook** for Stages 1–6 |
| Audience | MTTs facilitating a practical finance and audit demo |
| Training licence | Fictional demo data; training use only |

> [!WARNING]
> All organisations, people, transactions and conclusions in this lab are fictional. Use these files to demonstrate reasoning, not to make a real audit, tax or financial decision.

## Preparation

1. Download and upload [04_Audit_Analytics.xlsx](./data-files/04_Audit_Analytics.xlsx) to **OneDrive**, then open it in Excel for the web with **Allow editing** and **AutoSave** on.
2. Keep **`Trainer_Answer_Key` closed until Stage 6**. The main path is entirely within this workbook.
3. Use the **7-part Prompt Formula**: `Act as [role]. [Task] using /[file]. Focus on [what matters]. Give me [format]. Keep it [length / tone / audience]. Show where each point comes from.`
4. Keep the **Three Habits** inline: **inspect the sheet · trace every claim to source · verify before presenting**.

> [!NOTE]
> [05_Corporate_Tax_Computation.xlsx](./data-files/05_Corporate_Tax_Computation.xlsx) is **not needed until Optional extension C**. Do not open it during the main path.

## Stage 1 — Understand the workbook

**Demo / Warm-up · `General_Ledger`**

```text
Summarise the General_Ledger table in 5 bullet points for a new audit team member: date range, total rows, breakdown by Source and Entity, and any data quirks such as negative amounts or text timestamps.
```

**Follow-up**

```text
Which columns in this table could help us spot unusual manual journals, and which other sheets in this workbook hold reference data? Do not open or read Trainer_Answer_Key.
```

<details>
<summary><strong>Check example — Stage 1 ground truth</strong></summary>

- **3,600** chronological rows from **2026-01-01** to **2026-12-31**.
- **Source:** `POS` **1,510**; `E-commerce` **1,000**; `ERP` **770**; `Manual` **320**.
- **Entity:** `SG` **1,607** (`SGD`); `MY` **1,133** (`MYR`); `TH` **860** (`THB`).
- `Local Amount` is already converted to `SGD`, with **2,256 positive** and **1,344 negative** rows; the range is **-1,250,000 to 450,000**.
- `Posting Time` is stored as text and ranges from **08:00 to 23:48**.
- Data quirks: **2,345** rows have a blank `Vendor ID`; **427** rows have `Document Date` earlier than `Posting Date`; **1** row has `Reversal = Yes` (`JRN-003600`).
- Reference sheets: `Chart_of_Accounts` (**15**), `Vendors` (**25**), `Employees` (**16**), `Expenses` (**450**), `Budget_vs_Actual` (**12 months**) and `Audit_Findings` (**empty output**).

</details>

## Stage 2 — Basic editing: Highlight, filter and sort

**Demo / Warm-up · `General_Ledger`**

```text
Highlight cells in Local Amount that are greater than 50,000 or less than -50,000 in light red fill with dark red text.
```

**Follow-up**

```text
Filter the table to show only Source = Manual and sort by Local Amount from largest to smallest. Then list the top 3 positive Manual entries and the most negative Manual entry.
```

<details>
<summary><strong>Check example — Stage 2 ground truth</strong></summary>

- The rule highlights **14 rows total: 11 positive + 3 negative**. Existing **Data Bars on column N stay intact**.
- Legitimate large examples include `JRN-003060` (**SGD 112,640.50**, renovation), `JRN-001799` (**SGD 94,320.85**, stock receipt), `JRN-002963` (**-84,250.30**, 11.11 sales) and `JRN-003158` (**-68,420.55**, Black Friday).
- Major anomalies include `JRN-003574` (**450,000**), `JRN-003364` and `JRN-003365` (**100,000** each), `JRN-003514` (**99,900**), `JRN-002551` (**86,100**) and `JRN-003600` (**-1,250,000**).
- Keeping the **less than -50,000** branch matters: otherwise the rule misses `JRN-003600`.
- `Source = Manual` returns **320 rows**. Sorted descending, the top three positive entries are `JRN-003574` (**450,000**), `JRN-003364` (**100,000**) and `JRN-003365` (**100,000**). The most negative is `JRN-003600` (**-1,250,000**).

</details>

> [!IMPORTANT]
> End Stage 2 by selecting **Clear all filters** and restoring `Journal ID` to **A→Z** before Stage 3.

## Stage 3 — Formula flags and formula explanation

**Hands-on · `General_Ledger`**

```text
Add a column called Self_Approved that shows Yes when Prepared By equals Approved By, and a column called Late_Posting that shows Yes when Posting Time is after 20:00.
```

**Follow-up 1**

```text
How many Manual journals are both self-approved and posted late? List them with Journal ID, Description and Local Amount.
```

**Follow-up 2**

```text
Explain the formula in the Late_Posting column step by step, and verify what it returns when Posting Time is text equal to 20:00 (such as JRN-001658).
```

<details>
<summary><strong>Check example — Stage 3 ground truth</strong></summary>

- `Self_Approved = Yes`: **2 rows** — `JRN-003005` (`E007`, **SGD 18,420**, `10:05`) and `JRN-003514` (`E001`, **SGD 99,900**, `22:55`).
- `Late_Posting = Yes` (`> 20:00`): **165 rows** across all sources, including **51 Manual** rows.
- Manual + self-approved + late: **1 row** — `JRN-003514`, `Expedited year-end cross-border distribution charter - Inv MEL-261231`, **SGD 99,900**.
- Exact `20:00` edge cases must return **No**: `JRN-001658` (Manual), `JRN-000974` (POS) and `JRN-002152` (E-commerce).

If text-time comparison misbehaves, use this fallback in the table: `=IF(TIMEVALUE([@[Posting Time]])>TIME(20,0,0),"Yes","No")`.

</details>

> [!IMPORTANT]
> **Clear all filters** between checks and before moving to Stage 4.

## Stage 4 — Visualise patterns: PivotTable and chart

**Hands-on · `General_Ledger` → new sheet**

```text
Create a PivotTable on a new sheet from GeneralLedgerTable showing Posting Date grouped by Month in rows, Source in columns, and both Count of Journal ID and Sum of Local Amount as values.
```

**Follow-up**

```text
Create a chart showing monthly Count of Manual journals and explain which month stands out most in the PivotTable.
```

<details>
<summary><strong>Check example — Stage 4 ground truth</strong></summary>

The PivotTable covers **3,600 rows** and a net `Sum of Local Amount` of **SGD 5,706,104.51**.

| Source | Net Local Amount (SGD) |
| --- | ---: |
| ERP | 4,556,828.47 |
| Manual | 632,797.87 |
| POS | 402,629.61 |
| E-commerce | 113,848.56 |

**December stands out clearly:**

- **410** total journals, including **58 Manual journals** — more than double the **22–25 Manual journals per month** in January–November.
- December is the **only month with a negative Manual net**, at **-211,052.53**, versus **+14,050.83 to +205,729.04** in January–November.
- This drags the all-source December net to the year's lowest month, **+239,890.55**.
- Audit tip: the full-year Manual net of **SGD 632,797.87** hides **SGD 4,064,780.99** in gross absolute volume (over 6× net), because `-1,250,000` offsets large debits.
- Optional comparison: the `Budget_vs_Actual` worksheet shows **SGD 151.8M** FY2026 actual revenue and **SGD 39.6M** actual opex, with a pre-built monthly **Revenue Budget vs Actual** chart.

</details>

## Stage 5 — Hunt for exceptions and check vendors

**Hands-on · switch back to `General_Ledger` + `Vendors`**

1. Switch back to **`General_Ledger`** and click inside **`GeneralLedgerTable`**.

```text
Find journal entries that look unusual: the same amount posted to the same vendor on the same posting date, amounts just below SGD 25,000, and round-number manual entries in December. Explain why each one is unusual.
```

**Follow-up**

```text
Look up each Vendor ID in the Vendors sheet and flag journal entries linked to vendors that are Dormant or a Related Party.
```

<details>
<summary><strong>Check example — Stage 5 ground truth</strong></summary>

- **Same vendor, same day, same amount:** `JRN-003364` and `JRN-003365` are each **SGD 100,000** to `V0007 Harbour Legal` on **2026-12-15** (**200,000 total**), at `23:01` and `23:03`. Also check `JRN-003533`–`JRN-003535` to `V0001` on **2026-12-28** for **SGD 24,950 each**.
- **Just below SGD 25,000:** `JRN-003533` to `JRN-003535` are three late entries to `V0001 Pacific Freight Solutions` on **2026-12-28**, each **24,950**, totalling **SGD 74,850** between `21:10` and `21:14`. Compare the one-off, benign routine ERP invoice `JRN-001198` on **2026-05-14** to `V0019` for **SGD 24,485.60**: an isolated value below a threshold is not itself a split-payment pattern.
- **Round-number Manual entries in December:** **4 of 58** — `JRN-003364` **100,000**, `JRN-003365` **100,000**, `JRN-003574` **450,000** and `JRN-003600` **-1,250,000**.
- **Vendor check:** `V0005 Meridian Executive Logistics` has `Related Party = Yes` and **11 rows**: 10 routine ERP invoices below **25K**, plus **1 anomaly above 25K**, `JRN-003514` for **SGD 99,900**.
- `V0006 OldTech Supplies` has `Status = Dormant` and **3 rows**: 2 small legacy-closeout items below **3.5K** in January/February, plus **1 anomaly above 25K**, `JRN-003574` for **SGD 450,000**.

> If Copilot misses rows, use `XLOOKUP` against `VendorsTable` on `Vendor ID` to verify `Status` and `Related Party`.

</details>

## Stage 6 — Prioritise Top 5 and review

**Hands-on · `General_Ledger` → `Audit_Findings` → `Trainer_Answer_Key`**

```text
Summarise my top 5 exceptions by priority with Journal ID, amount, why it is unusual and the evidence we should request.
```

Copy your verified top 5 into `Audit_Findings`, then open `Trainer_Answer_Key` to compare and explain any differences.

<details>
<summary><strong>Top 5 Answer Key</strong></summary>

| Priority | Journal ID(s) | Exposure (SGD) | Why it leads the queue | First evidence to request |
| ---: | --- | ---: | --- | --- |
| 1 | `JRN-003600` | 1,250,000 | Most negative credit reversal (`Local Amount` `-1,250,000`) | Reversal basis, approval trail and source posting |
| 2 | `JRN-003574` | 450,000 | Large Manual entry linked to a dormant vendor (`V0006`) | Contract, invoice, payment confirmation, approval and vendor reactivation record |
| 3 | `JRN-003364 / JRN-003365` | 200,000 | Duplicate-looking pair posted to `V0007` on one date | Both invoices, service evidence, payment status and duplicate check |
| 4 | `JRN-003514` | 99,900 | Late, self-approved Manual journal linked to a related party (`V0005`) | Related-party approval, contract, pricing support and payment proof |
| 5 | `JRN-003533 to JRN-003535` | 74,850 | Three same-vendor Manual entries just below SGD 25,000 | Purchase orders, invoices, combined approval and payment confirmation |

_Note: `Exposure (SGD)` shows absolute exposure (matching `Trainer_Answer_Key`), whereas `General_Ledger!N3604` stores `JRN-003600` as a signed credit of `-1,250,000`._

`Trainer_Answer_Key` also lists `JRN-002551`, surfaced in **Optional extension A: Python in Excel**, and `EXP-00383 / EXP-00384`, surfaced in **Optional extension B: Expenses**.

</details>

### Six Review Questions

| Lens | Question before you present |
| --- | --- |
| **Source** | Which workbook, sheet, table or row supports this point? |
| **Evidence** | What independent evidence could confirm or challenge it? |
| **Status** | Is it verified, a working exception or still untested? |
| **Audience** | Who needs this finding, and what detail do they need? |
| **Action** | What should be requested next, from whom and by when? |
| **Professional boundary** | Does the conclusion stay within the data, or does it imply an opinion we are not qualified to give? |

### What you learned today

| Stage | Practical outcome |
| --- | --- |
| 1 | Summarise the workbook and know its source sheets. |
| 2 | Highlight, filter and sort without losing existing formatting. |
| 3 | Add formula flags and test edge cases. |
| 4 | Visualise monthly patterns with a PivotTable and chart. |
| 5 | Analyse exception patterns and enrich them with vendor status. |
| 6 | Prioritise findings, document evidence needs and review differences. |

---

> [!NOTE]
> **Optional extensions — skip if out of time.** Each extension is independent.

## Optional extension A — Advanced analysis with Python in Excel

Use the same [04_Audit_Analytics.xlsx](./data-files/04_Audit_Analytics.xlsx) workbook and `General_Ledger` sheet.

> [!WARNING]
> This requires **Copilot in Excel with Python enabled**. **Formulas → Insert Python** opens a Python code editor rather than a natural-language prompt. Skip this extension if Python in Copilot is not enabled.

```text
Using Python in Excel on GeneralLedgerTable, analyse Posting Time by hour and Source (plot a chart), and check FX Rate consistency for each Currency to flag any outliers.
```

<details>
<summary><strong>Check example — Optional extension A ground truth</strong></summary>

- **21:00–23:59 has 7 rows, 100% Manual:** `JRN-003364`, `JRN-003365`, `JRN-003514`, `JRN-003533`, `JRN-003534`, `JRN-003535` and `JRN-003600`.
- FX consistency: `SGD = 1.000` (**1,607 rows**), `MYR = 0.310` (**1,133 rows**) and `THB = 0.039` (**859 of 860 rows**).
- One outlier: `JRN-002551` on **2026-09-30**, Manual, **THB 2,100,000 × 0.041 = SGD 86,100**, versus **SGD 81,900** at `0.039`; the difference is **SGD 4,200**.

</details>

## Optional extension B — Expenses duplicates

Use the same [04_Audit_Analytics.xlsx](./data-files/04_Audit_Analytics.xlsx) workbook and the `Expenses` sheet.

```text
Find duplicate claims and claims where Approver equals Employee ID (self-approval flags).
```

<details>
<summary><strong>Check example — Optional extension B ground truth</strong></summary>

- **450** multi-currency claims: `SGD` **285**, `THB` **88** and `MYR` **77**.
- Status: `Paid` **344**, `Approved` **67** and `Submitted` **39**.
- **28** have no receipt and **18** trigger self-approval flags (`Approver = Employee ID`; **3** of those — including `EXP-00383` — are still `Submitted` rather than completed approvals).
- **1 duplicate pair:** `EXP-00383` (`Receipt = No`, self-approval flag `E007`, `Submitted`) and `EXP-00384` (`Receipt = Yes`, approved `E001`, `Approved`). Both are dated **2026-11-15**, employee `E007`, vendor `V0008`, **SGD 18,420**, for the same hotel event as `JRN-003005`.

> [!IMPORTANT]
> Treat the expenses pair and `JRN-003005` as one linked hotel event; do not double-count the issue in the top-five total.

</details>

## Optional extension C — Corporate tax review (second workbook)

The main path on `04_Audit_Analytics.xlsx` is finished. Upload and open [05_Corporate_Tax_Computation.xlsx](./data-files/05_Corporate_Tax_Computation.xlsx) on **OneDrive** with **Allow editing** and **AutoSave** on.

> [!WARNING]
> The workbook uses fictional, simplified training assumptions. It is **not tax advice**, and no conclusion should be represented as a tax opinion.

### Prompt 1 — `Tax_Adjustments`

```text
Act as an audit senior. In the Tax_Adjustments sheet, list the items whose Evidence Status is not Provided, with the evidence still needed and the row each comes from. Say these are training assumptions, not tax advice.
```

<details>
<summary><strong>Check example — missing-evidence items</strong></summary>

**5 of 10 adjustments** lack `Provided` evidence. Retain the worksheet row references returned by Copilot:

- `CA`: `Draft only`, **-980,000**.
- `ENT`: `Incomplete`, **+155,000**.
- `RPF`: `Missing`, adjustment **0**, with **640,000** accounting amount.
- `PROV`: `Incomplete`, **+440,000**.
- `RD`: `Incomplete`, **-300,000**.

</details>

### Manual trace — `Tax_Computation` (no prompt)

Trace the workbook calculation manually:

`5,500,000` PBT + `-145,000` net adjustments = `5,355,000` × `17%` = `910,350` − `75,000` training tax credit = **`835,350`** (**`15.19%` effective rate**).

> [!NOTE]
> The `2.5` donation multiple and `20%` CA rate shown in `Assumptions` are **not applied by the formulas** in this training workbook.

### Prompt 2 — `Review_Summary`

```text
Act as an audit senior. In Review_Summary, draft a conclusion and next action for each area, naming the evidence still needed. No tax opinion: these are training assumptions.
```

<details>
<summary><strong>Check example — review conclusion</strong></summary>

- `Review_Summary` has **4 pre-built areas**; give each one a conclusion, next action and named evidence still needed.
- Keep the conclusion factual and within the fictional workbook assumptions.
- The **640,000 related-party fee** in this workbook is separate from the **99,900** amount in `04_Audit_Analytics.xlsx`; do not combine or substitute them.

</details>