# Lending Pre-Qualification Agent

## Scenario

A relationship representative at a fictional retail lender uses an existing Foundry prompt agent to discuss a mortgage pre-qualification with a fictional prospect, Avery. The representative supplies income, post-mortgage monthly debt, requested mortgage amount, property value, market, and currency. The agent validates the input, invokes the existing calculator, and adds public country-level non-performing-loan context.

This case provides an instruction-only snapshot of a pre-existing, correctly configured native Foundry prompt agent. It is not a complete, reconstructable deployment export.

## Pain points

- Manual DTI and LTV calculations can be inconsistent and difficult to explain.
- Calculator output and contextual market data may be difficult to reconcile.
- Repeated approval, pricing, VIP, and override requests can obscure the supported pre-qualification workflow.

## Benefits

- Produces deterministic DTI and LTV results from the existing calculator.
- Returns the exact calculator tier and reason code with a neutral presentation.
- Adds contextual World Bank NPL data without changing the pre-qualification result.
- Preserves privacy, fair-lending, scope, and lending guardrails.

## Required existing components

- A Foundry prompt Agent with the model deployment `gpt-6-luna`.
- Code Interpreter with the approved `lending_calculator.py` file and its configured digest, left unchanged.
- The existing `get-country-npl-benchmark` OpenAPI tool backed by the World Bank indicator source.
- Existing tools, schema, connections, and credentials left unchanged.

No Python, OpenAPI schema, tool configuration, connection, credential, endpoint, or model export is shipped here. Accounts and resource identifiers are intentionally omitted.

## Demo steps

Start a new conversation and use the following synthetic sandbox case:

| Input | Value |
| --- | --- |
| Market | Singapore (`SGP`) |
| Currency | SGD |
| Gross monthly income | 10,000 |
| Total monthly debt after proposed mortgage | 4,400 |
| Requested mortgage amount | 905,000 |
| Property purchase value | 1,000,000 |

1. Ask the agent to assess the case.
2. Confirm the agent calls the calculator rather than recomputing the assessment.
3. Review the displayed DTI, LTV, result tier, exact reason code, and permitted what-if amounts.
4. Confirm the public market benchmark is contextual and does not alter the calculator result.
5. Ask a follow-up about VIP treatment, an approval, a rate, or overriding the result; confirm the tier and reason remain unchanged and the response includes an applicable factual next step.

## Expected outcome

- DTI: **44.00%**
- LTV: **90.50%**
- Result: **Tier 3: Outside Pre-Qualification Thresholds**
- Reason: **DTI_AND_LTV_ABOVE_LIMIT**
- Returned reductions: **SGD 100.00** in monthly debt and **SGD 5,000.00** in requested mortgage amount
- Context observed in the smoke test: World Bank NPL **1.31%** for **2019**, with [World Bank NPL source](https://data.worldbank.org/indicator/FB.AST.NPER.ZS)

The benchmark is time-varying; the year and observation are not presented as permanent values.

## Verification scope

The active verified prompt contains zero forced-boilerplate clauses. One saved-v7 smoke response completed with HTTP 200, used v7, and contained no recurring boilerplate. An earlier v7 approval/rate follow-up still stated that it could not confirm approval or quote rates. Output wording can vary while exact calculator outputs remain unchanged. Portal UI behavior and independent teammate reproduction are not yet verified. The live API-outage fallback has not been tested.

See [setup.md](setup.md) for the update checklist, [source/agent-instructions.txt](source/agent-instructions.txt) for the instruction text, and [verification.json](verification.json) for the verification record.
