# Credit Delinquency Root-Cause Agent

[繁體中文（台灣）](docs/zh-tw/README.md) | [简体中文](docs/zh-cn/README.md) | [日本語](docs/ja-jp/README.md) | [한국어](docs/ko-kr/README.md)

**From a delinquency spike to an investigation plan:** a short Python demo in which three AI roles, running on one Microsoft Foundry model, help a Credit Risk Manager decide what to check before changing underwriting rules.

**Audience:** MTTs presenting Microsoft Foundry to financial-services customers. **Format:** one command, one report, no front end.

> **Demo only.** All companies, loans, people, products, controls, and incidents in this case are fictitious. Do not use the report as a credit decision, underwriting recommendation, fraud determination, or production policy.

## Business Scenario

Contoso Bank is a fictitious retail lender. Its Digital Unsecured Personal Loan portfolio normally books 1,000 synthetic loans per monthly origination vintage. For this teaching cohort, early delinquency means a loan reached at least 30 days past due at any point within 90 calendar days of origination (`ever_30dpd_within_90d`).

All four vintages below had completed the 90-day observation window by the `2026-08-05` cut-off:

| Origination vintage | 2026-01 | 2026-02 | 2026-03 | 2026-04 |
|---|---:|---:|---:|---:|
| Early delinquency | 2.00% | 2.50% | **4.80%** | 2.10% |
| Delinquent / booked | 20 / 1,000 | 25 / 1,000 | **48 / 1,000** | 21 / 1,000 |

The Credit Risk Manager knows **what** changed but not **why**. A new `CAMP-SPRING` acquisition campaign continued into April, `TEAM-D` joined in March, and an income-verification fallback had increased before both events. The question for the demo is:

> Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?

| Evidence clue | Exact demo observation |
|---|---|
| Fallback drift began first | `stated_fallback` reached **16.0%** in `2026-02 H2`, before `CAMP-SPRING` first appeared on `2026-03-02` or `TEAM-D` first appeared on `2026-03-11`. |
| March composition changed | `stated_fallback` reached **38.0%** in `2026-03`; a January-to-March rate-mix decomposition attributes **+2.42 pp** of the `+2.80 pp` increase to fallback mix. |
| Competing explanations did not move together | `CAMP-SPRING` remained active in April while its fallback cohort fell from 160 to 30 loans; `TEAM-D` remained active with 2/120 March and 3/160 April early delinquencies, while the portfolio rate recovered to 2.10%. |

| | |
|---|---|
| **Goal** | Rank possible explanations and choose evidence-backed checks. |
| **You run** | One Python command. |
| **You get** | One report with a leading hypothesis, competing explanations, evidence gaps, and next checks. |

## Pain points and benefits

| Pain point | What the demo shows |
|---|---|
| Monthly totals show the spike but not the mechanism. | The loan-level tool compares income-verification paths, campaigns, score-band mix, and review routing. |
| Several conditions changed near the same time. | A rate-mix decomposition separates composition change from within-group rate change. |
| A similar past incident can bias the team. | Two past reviews guide the checks without treating historical root causes as current proof. |
| A persuasive argument can turn an observation into a decision. | The final report states hypotheses, evidence limits, and human ownership instead of changing policy or blaming a team. |

## How the demo works

You run one command. Three roles then work one after another, each passing its findings to the next:

| Role shown in the output | What it does |
|---|---|
| **Data analyst** (`DataAnalysisAgent`) | Validates and aggregates all 4,000 loan rows; calculates the exact vintage, verification, campaign, and review-team evidence. |
| **Past-case reviewer** (`KnowledgeAgent`) | Reads one relevant income-verification review and one contrasting co-brand card fraud review, then explains how each does or does not apply. |
| **Report writer** (`ReportAgent`) | Combines the evidence, ranks the explanations, lists evidence gaps, and proposes checks. |

Python tools calculate and validate the numbers, so the model does not infer them from raw rows. Microsoft Agent Framework passes a compact JSON evidence package from `DataAnalysisAgent` to `KnowledgeAgent` and `ReportAgent`. Tool outputs and the two past reviews are sent to the Foundry model, so they do not stay only on your computer. All three roles use one existing Microsoft Foundry model deployment.

The demo creates no agents, projects, deployments, APIs, databases, or front end in Foundry.

## Key takeaway and talking point

- **From detection to investigation:** A dashboard or Copilot review can show the delinquency movement. This demo asks why it moved and what the team should verify next.
- **Tools calculate; agents explain:** Exact counts and rates come from Python. The model turns the evidence into a readable investigation.
- **Hypotheses, not verdicts:** The report ranks explanations and records what is still missing. The Credit Risk Manager makes the final judgment.
- **Realistic scale, small context:** The CSV has 4,000 synthetic loans, but the model receives compact aggregated evidence rather than thousands of raw rows.

## Start the demo

> **Next:** open [SETUP.md](SETUP.md#before-you-start) and follow it from top to bottom. You will sign in, configure an existing Foundry project, run the investigation, and interpret the report.

You need Python 3.11 or later, Azure CLI, and a Foundry project with a model deployment that supports tool calling through the Responses API (Windows PowerShell/CMD or macOS/Linux bash/zsh). **Model requests incur charges.**

## Data and related material

All records are fictitious. The demo uses a global teaching scenario and does not describe a real Contoso Bank or any regulatory threshold.

| File | What it holds |
|---|---|
| [loan_originations.csv](data/loan_originations.csv) | 4,000 synthetic booked loans across four monthly vintages |
| [portfolio_monthly_summary.csv](data/portfolio_monthly_summary.csv) | 16 monthly rows across the target portfolio and three context-only comparison products |
| [risk_monitoring_metrics.csv](data/risk_monitoring_metrics.csv) | 16 monthly risk rows, including targets, vendor labels, and risk ratings |
| [Income-verification review](knowledge/review_2025_income_verification_fallback.md) | Relevant 2025 past case about a verification timeout and fail-open path |
| [Co-brand card fraud review](knowledge/review_2024_cobrand_card_synthetic_id_ring.md) | Contrasting 2024 case about a synthetic-identity fraud ring |

[DATA_DICTIONARY.md](DATA_DICTIONARY.md) defines every field, the frozen count tables, the public magnitude reference, the validation checks, and the evidence boundaries.

## Appendix: Microsoft Learn alignment

**Course:** [AI-3026-A: Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/courses/ai-3026)

| Learn module | Applied in this demo |
|---|---|
| [Develop an AI agent with Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/) | Connect to Foundry and expose local validation and document-reading functions as agent tools |
| [Orchestrate a multi-agent solution using Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/) | Apply [sequential orchestration](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/5-use-sequential-orchestration): analysis, past-case review, then reporting |

This is an industry extension of those objectives, not a replacement for the official labs. The agents run locally against an existing model deployment.
