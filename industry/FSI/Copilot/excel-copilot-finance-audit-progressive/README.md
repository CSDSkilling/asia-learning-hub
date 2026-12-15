**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/README.md) · [繁體中文](./locales/zh-TW/README.md) · [日本語](./locales/ja/README.md) · [한국어](./locales/ko/README.md)

# Microsoft 365 Copilot in Excel — Progressive Finance & Audit Demo

> [!WARNING]
> This package uses fictional training data for Meridian Retail Group Pte. Ltd. Copilot proposes; the team verifies. It is not audit, tax or credit advice.

## Scenario

An FSI credit, finance and audit team is reviewing a borrower, **Meridian Retail Group Pte. Ltd.**, with 18 stores across SG/MY/TH, 1 e-commerce platform and 3 distribution centres (DCs). For FY2026, ended 31 Dec 2026, the group reports:

- Revenue of SGD 151.8M, up 20.1%; gross profit of SGD 45.1M, up 15.1%.
- Opex of SGD 39.6M, up 25.7%; PBT of SGD 5.5M, down 28.6%.
- Inventory of SGD 29.7M, up 42.8%; trade receivables of SGD 13.9M, up 67.5%.
- A 20 Feb 2027 board deadline to explain the deterioration and identify review priorities.

This package uses a **realistic, expanded single-workbook dataset**: 3,600 chronological GL entries, 450 multi-currency expense claims, 25 regional vendors and 16 employees. Anomalies are naturally buried in Sep/Nov/Dec behind authentic, non-spoiler accounting descriptions. The progression moves from beginner orientation to advanced Copilot in Excel analysis without changing workbooks.

## Pain points

- Sampling thousands of transactions can miss patterns spread across accounts, months and currencies.
- High-value items, manual postings and duplicates are difficult to isolate through 3,600+ rows.
- Manual filtering, formulas, pivots and vendor comparisons are slow and inconsistent to reproduce.
- Fast conclusions still need traceable evidence, clear status labels and accountable human review.

## Benefits

- Progresses from understanding and highlighting to formulas, PivotTables, exceptions and prioritisation.
- Accelerates transaction triage while preserving access to the underlying records.
- Builds auditable outputs that another reviewer can reproduce and challenge.
- Keeps the team in control of conclusions, professional judgement and follow-up actions.

## Demo steps

Run all six progressive stages on [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx):

```mermaid
flowchart LR
    A["1. Understand"] --> B["2. Highlight, Filter & Sort"]
    B --> C["3. Formula Flags & Explain"]
    C --> D["4. PivotTable & Chart"]
    D --> E["5. Exceptions & Vendors"]
    E --> F["6. Top 5 & Review"]
```

### 60-minute main path

Follow the step-by-step [Lab guide](./lab.md) (with ready-to-copy prompts in [Prompt pack](./prompt-pack.md)) for all stages below:

| Phase | Time | What it showcases |
| --- | ---: | --- |
| Preparation | 6 min | Open the main workbook, confirm access and AutoSave, then cover the prompt formula and three habits. |
| 1. Understand | 3 min — demo/warm-up | Orient to sheets, fields, period, currency and review scope. |
| 2. Highlight, Filter & Sort | 4 min — demo/warm-up | Surface a high-value shortlist and organise candidate entries. |
| 3. Formula Flags & Explain | 11 min — hands-on | Create repeatable risk flags and ask Copilot to explain the formula logic. |
| 4. PivotTable & Chart | 9 min — hands-on | Summarise monthly activity and expose the December **Manual** spike. |
| 5. Exceptions & Vendors | 12 min — hands-on | Verify duplicate, split and round-number patterns, then enrich with vendor status. |
| 6. Top 5 & Review | 9 min — hands-on | Prioritise the strongest findings and record them in `Audit_Findings`. |
| Final review | 6 min — review | Check sources, status labels, answer-key alignment and next actions. |
| **Total** | **60 min** | **6 min preparation + 7 min demo/warm-up + 41 min hands-on + 6 min review.** |

Optional post-demo extensions:

- **Optional A — Python in Excel on 04:** quantify selected patterns with Python in [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx).
- **Optional B — Expenses duplicates on 04:** investigate duplicate and repeat expense claims in [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx).
- **Optional C — Corporate Tax:** apply the review approach to [`05_Corporate_Tax_Computation.xlsx`](./data-files/05_Corporate_Tax_Computation.xlsx).

## Demo outcome

By the end, the presenter/team produces:

- A workbook overview and highlighted high-value shortlist.
- Auditable formula flags with explainable logic.
- A monthly PivotTable and chart exposing the December **Manual** spike.
- A verified exception shortlist and vendor risk flags.
- A prioritised Top 5 in `Audit_Findings`, checked against `Trainer_Answer_Key`.

## Prerequisites

- A Microsoft 365 Copilot licence.
- Excel on desktop or web.
- OneDrive or SharePoint with AutoSave and **Allow editing** enabled.
- Optional Python in Excel capability for Optional A.

## Files in this package

| File | Purpose |
| --- | --- |
| [`./lab.md`](./lab.md) | Step-by-step lab for the 60-minute main path and optional extensions. |
| [`./prompt-pack.md`](./prompt-pack.md) | Ready-to-use prompts for each stage. |
| [`./instructor-guide.md`](./instructor-guide.md) | Facilitation cues, pacing and review guidance. |
| [`./data-files/04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx) | **409 KB**; 3,600 GL + 450 Expenses + 25 Vendors + 16 Employees + Budget vs Actual + `Audit_Findings` + `Trainer_Answer_Key`. |
| [`./data-files/05_Corporate_Tax_Computation.xlsx`](./data-files/05_Corporate_Tax_Computation.xlsx) | **13 KB**; Optional C only. |
| Localised docs (`./locales/`) | English (root) is the primary version. Translations: [简体中文](./locales/zh-CN/README.md) · [繁體中文](./locales/zh-TW/README.md) · [日本語](./locales/ja/README.md) · [한국어](./locales/ko/README.md). |

## Quick reference

### 7-part Prompt Formula

`Act as [role]. [Task] using /[file]. Focus on [what matters]. Give me [format]. Keep it [length / tone / audience]. Show where each point comes from.`

### Status Labels

- `✓ Confirmed` — directly supported by a checked source.
- `≈ Inferred` — reasoned from available evidence.
- `? Assumed` — dependent on an explicit assumption.
- `⇄ Conflicting` — evidence points in different directions.
- `… Unresolved` — further evidence or follow-up is required.

### Six Review Questions

1. **Source** — Where did the information come from?
2. **Evidence** — What record or calculation supports the point?
3. **Status** — Is it confirmed, inferred, assumed, conflicting or unresolved?
4. **Audience** — Who will use it, and at what level of detail?
5. **Action** — What should the team verify or do next?
6. **Professional boundary** — Does it stay within the demo scope and avoid presenting advice?
