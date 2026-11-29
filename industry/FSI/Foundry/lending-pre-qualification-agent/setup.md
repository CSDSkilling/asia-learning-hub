# Setup

This procedure updates only an existing, correctly configured native Foundry prompt Agent. It does not create a tenant, deployment, tool, connection, or complete export.

## Apply the snapshot

1. Open the existing Agent and inventory its current configuration before making changes:
   - model deployment `gpt-6-luna`;
   - Code Interpreter with the approved `lending_calculator.py` file;
   - that file's configured digest;
   - `get-country-npl-benchmark` OpenAPI tool and its existing World Bank source;
   - existing schemas, tools, connections, credentials, and selectors.
2. Confirm the inventory is correct and leave the components unchanged. Do not replace or regenerate the calculator, schemas, tools, connections, credentials, or endpoint; only the selector is intentionally changed to pin the newly saved version.
3. Apply the unchanged text from [source/agent-instructions.txt](source/agent-instructions.txt) to the Agent instructions only.
4. Save a new version and record its identity in your local release record. Use immutable versions, confirm the current selector, and pin the exact saved version. See the [Foundry Agent configuration guidance](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent).
5. Avoid selecting `@latest` so later changes cannot drift the demo unexpectedly. No separate publish action is required for a stable endpoint.

## Smoke check

Start a new conversation and use the synthetic Singapore fixture in the [README](README.md). Confirm:

- DTI `44.00%` and LTV `90.50%`;
- `Tier 3: Outside Pre-Qualification Thresholds`;
- exact reason code `DTI_AND_LTV_ABOVE_LIMIT`;
- returned reductions of `SGD 100.00` in monthly debt and `SGD 5,000.00` in mortgage amount;
- World Bank NPL `1.31%` for `2019` as observed in the smoke, noting that live observations can change;
- no mandatory recurring boilerplate.

The active verified prompt contains zero forced-boilerplate clauses. One saved-v7 smoke response completed with HTTP 200, used v7, and contained no recurring boilerplate. An earlier v7 approval/rate follow-up still stated that it could not confirm approval or quote rates. Output wording may vary, but calculator values, tier meaning, exact reason code, and guardrail behavior must remain unchanged.

## Reproduction and limits

Pass the instructions and this setup checklist to a teammate for setup reproduction in the existing environment. Portal UI and independent teammate reproduction remain unverified, and the live API-outage fallback remains untested.

This repository does not ship `lending_calculator.py`, an OpenAPI definition, a schema, tool or connection configuration, credentials, an endpoint export, account identifiers, or a runnable reconstruction package.
