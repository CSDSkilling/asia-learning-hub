# Store Sales Root-Cause Agent

[English](README.md) | [繁體中文](docs/zh-tw/README.md) | [简体中文](docs/zh-cn/README.md) | [日本語](docs/ja-jp/README.md) | [한국어](docs/ko-kr/README.md)

**From a sales drop to an investigation plan:** A short Python demo in which
three AI roles, running on a Microsoft Foundry model, help a Juniper Lane
Regional Operations Lead understand a sharp Footwear sales drop at the
Riverside store.

**Audience:** MTTs presenting Microsoft Foundry to retail customers.
**Format:** one command, one report, no front end. **Demo time:** 10-15 minutes
after setup.

## Business scenario

Juniper Lane's existing
[Weekly Store Performance & Promotion Review](../../Copilot/Weekly%20Store%20Performance%20%26%20Promotion%20Review/README.md)
already shows **what happened**. Across 2025-W19 to 2025-W22, Riverside
Footwear sales dropped sharply in W20 and remained below the weekly
`$54,000` target:

| Reporting week | Footwear net sales | Target attainment |
|---|---:|---:|
| 2025-W19 | `$51,862` | 96.0% |
| 2025-W20 | **`$36,161`** | **67.0%** |
| 2025-W21 | **`$42,438`** | **78.6%** |
| 2025-W22 | **`$35,309`** | **65.4%** |

The store's W22 feedback says that shoppers asked for wider sizes and several
left after not finding size 11. The Regional Operations Lead now has the
detailed daily inventory and store-operations files that were missing from
the earlier Copilot review.

`Footwear Refresh` is a 20% promotion running from 2025-W19 through 2025-W24
at Metro North stores Harbor Central and Pine Street. Riverside is in
Coastal East and is not currently covered by it.

The decision question is:

> Why did Footwear net sales at Riverside drop sharply in 2025-W20 and stay
> well below target through 2025-W22, and what should operations verify
> before transferring stock to Riverside or adding Riverside to the
> `Footwear Refresh` promotion?

| | |
|---|---|
| **Goal** | Rank the likely explanations and choose the next checks. |
| **You run** | One Python command. |
| **You get** | One report with evidence, unknowns, and an action-ready check list. |

## 60-second presenter story

> "Riverside Footwear fell from about $52,000 to $36,000 in one week.
> `Footwear Refresh` currently covers only Metro North, not Riverside. Before
> the team transfers stock to Riverside or adds the store to that 20%
> promotion, the regional lead wants to know why. This demo runs one fixed
> question through three roles:
> a data analyst validates 2,240 daily style-and-size records against the
> weekly report, a past-case reviewer checks two earlier store reviews, and a
> report writer ranks the explanations and lists what is still missing.
> The point is not to let an AI declare a cause; it is to turn a large,
> traceable dataset into a shorter, better investigation plan."

## Pain points and benefits

| Pain point | What the demo shows |
|---|---|
| Weekly totals reveal the drop but not whether availability caused it | Daily stock by style and size group is checked against a continuous inventory ledger |
| A store comment can be mistaken for proof | Structured data and store feedback are treated as different evidence |
| A sales rebound can be credited to one obvious change | W21 unit recovery is separated from an unexplained selling-price and mix shift |
| Similar past cases can dominate the discussion | Past reviews guide checks, but are not used as proof of the current cause |

## How the demo works

One command checks the local files, then three roles work one after another:

| Role (name shown in the code) | What it does |
|---|---|
| **Data analyst** (`DataAnalysisAgent`) | Reconciles 2,240 daily records to the weekly report, checks large and wide-size availability, compares store traffic, deliveries, and lead schedules |
| **Past-case reviewer** (`KnowledgeAgent`) | Reads one relevant size-allocation review and one non-matching promotion-display review |
| **Report writer** (`ReportAgent`) | Ranks the explanations, names the evidence gaps, and proposes the next checks |

Python tools do the file validation and calculations. Microsoft Agent
Framework passes their evidence through the three roles, and one existing
Microsoft Foundry model deployment writes the final investigation report.
The demo creates no Foundry agents or deployments; it only calls the existing
model.

## Why Foundry and Agent Framework

Pasting the CSVs into a chat can be useful for ad hoc exploration. This lab
shows a repeatable agent workflow for a larger retail dataset:

- Python validates 2,424 rows before any model request.
- Daily units and sales must tie exactly to the 16 Footwear rows in the weekly
  report.
- Every role has one job, and the report receives grounded calculations plus
  relevant past cases.
- Microsoft Entra signs in to the existing Foundry project; no API key is
  stored in the demo.

This is a developer lab, not a portal-agent or prompt-only upload demo. Use
Agent Builder or Copilot Studio when the learning objective is creating a
conversational knowledge agent; use this case when the objective is a
repeatable multi-agent investigation with deterministic local tools.

## Data

The first three CSVs are unchanged copies from the Copilot scenario. The daily
files are new, synthetic additions. All 2,424 rows are fictional.

| File | Rows | What it holds |
|---|---:|---|
| [store_weekly_sales.csv](data/store_weekly_sales.csv) | 64 | Weekly sales, targets, units, margin, and promotion flag for four stores |
| [promo_calendar.csv](data/promo_calendar.csv) | 3 | Footwear, apparel, and kitchen promotion periods |
| [store_feedback.csv](data/store_feedback.csv) | 5 | Store comments, including Riverside's W22 size-availability feedback |
| [footwear_daily_inventory_sales.csv](data/footwear_daily_inventory_sales.csv) | 2,240 | Daily inventory, deliveries, sales, and net sales for five styles across four size groups |
| [store_daily_ops.csv](data/store_daily_ops.csv) | 112 | Daily Footwear truck status, store traffic, and Footwear department lead |

The new daily inventory follows one continuous ledger for every store, style,
and size group. Tue/Fri replenishment, stock availability, units, and net
sales are linked rather than generated as independent summaries. Core and
large/wide demand is deliberately made realistic enough to investigate, but
the records remain synthetic teaching data.

The headline stockout share is measured across **70 large/wide opening
slots per week**: 5 styles x 2 size groups x 7 days. For example, Riverside
W20 has 47 of 70 slots opening with zero pairs. It means availability in the
ledger was broken in those slots; it does not by itself measure unmet shopper
demand.

For example, this is one `FW-101 / Wide (10W-12W)` row per day from Riverside
in W20. It is a small, presenter-friendly slice of the 2,240-row ledger:

| Date | Opening pairs | Delivered | Sold | Footwear truck |
|---|---:|---:|---:|---|
| 2025-05-12 | 10 | 0 | 8 | No delivery due |
| 2025-05-13 | 13 | 11 | 9 | Partial |
| 2025-05-14 | 4 | 0 | 4 | No delivery due |
| 2025-05-15 | 0 | 0 | 0 | No delivery due |
| 2025-05-16 | 0 | 0 | 0 | Missed |
| 2025-05-17 | 0 | 0 | 0 | No delivery due |
| 2025-05-18 | 0 | 0 | 0 | No delivery due |

Read [DATA_DICTIONARY.md](DATA_DICTIONARY.md) for column definitions, the
plain-language glossary, validation rules, and evidence boundaries. The report
also reads the [size-allocation precedent](knowledge/review_2024_size_curve_allocation.md)
and the [promotion-display counterexample](knowledge/review_2024_promo_display_mismatch.md).

## What a useful result looks like

The exact prose can vary, but a complete report should:

- show the four weekly Riverside sales results and the W20-W22 target misses;
- assess broken `US 11-12` and `Wide (10W-12W)` size runs using the 70-slot
  stockout numerator, delivery events, pairs sold per 1,000 visitors, and
  counter-evidence such as sales that rose after a missed delivery;
- explain that 62 extra pairs support the unit side of W21's rebound, while
  part of the dollar rebound remains a price or mix question;
- treat lack of promotion coverage as useful context, not a proven cause;
- compare Hillcrest and Metro North peers for evidence both for and against a
  promotion explanation;
- not blame the new department lead (`DL-03`) or assume steady door traffic
  proves unchanged demand;
- identify the absent lost-sale, physical count, DC manifest, and
  cost/freight/shrink/mix evidence;
- recommend verification before a transfer to Riverside or adding Riverside
  to `Footwear Refresh`, and end with a human decision boundary.

## Start the demo

Follow the six steps in [SETUP.md](SETUP.md#before-you-start).

You need Python 3.11 or later, Azure CLI, an existing Foundry project with a
model deployment (Windows PowerShell/CMD or macOS/Linux bash/zsh).
**Model requests incur charges.**

## Key takeaway and talking point

- **From detection to investigation:** the Copilot case shows what happened;
  this Foundry case asks why and what should be checked next.
- **Tools calculate, agents explain:** the 2,240-row ledger and exact weekly
  tie-out are validated in Python; the model organizes evidence into a
  readable investigation report.
- **Hypotheses, not verdicts:** the Regional Operations Lead chooses the
  operational response. The demo never changes stock, orders inventory, sets
  a promotion, or blames an employee.

## Appendix: Microsoft Learn alignment

**Course:** [AI-3026-A: Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/courses/ai-3026)

| Learn module | Applied in this demo |
|---|---|
| [Develop an AI agent with Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/) | Connect to Foundry and expose local retail analysis and document-reading functions as agent tools |
| [Orchestrate a multi-agent solution using Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/) | Apply sequential orchestration: data analysis, past-case review, then reporting with shared evidence |

This is an industry extension of those objectives, not a replacement for the
official labs. The agent roles run locally against an existing model
deployment.
