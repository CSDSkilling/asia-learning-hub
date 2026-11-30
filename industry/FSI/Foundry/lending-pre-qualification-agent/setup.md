# Setup

[繁體中文](setup.zh-TW.md)

This procedure updates only an existing, correctly configured native Foundry prompt Agent. It does not create a tenant, deployment, tool, connection, or complete export.

## Apply the snapshot

1. Open the existing Agent and inventory its current configuration before making changes:
   - model deployment `gpt-6-luna`;
   - Code Interpreter with the approved `lending_calculator.py` file;
   - that file's configured digest;
   - `get-country-npl-benchmark` OpenAPI tool and its existing World Bank source;
   - existing schemas, tools, connections, credentials, and selectors.
2. If a required component is missing or the calculator digest differs from the approved SHA-256 in [source/agent-instructions.txt](source/agent-instructions.txt), stop and report the problem. Do not replace or regenerate the calculator, schemas, tools, connections, credentials, or endpoint.
3. Apply the unchanged English text from [source/agent-instructions.txt](source/agent-instructions.txt) to the Agent instructions only. Do not paste either language version of this guide as instructions.
4. Save a new immutable version and record its identity in your local release record. Do not assume its version number will be v7.
5. Pin the existing stable endpoint's selector to that exact saved version and verify the selected version before testing. This selector update is the only permitted non-instruction configuration change. Avoid `@latest` so later changes cannot drift the demo. The historical record used `FixedRatio`, v7, and 100% traffic; those are recorded values, not instructions to select v7 again. See the [Foundry Agent configuration guidance](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent).

This existing stable-endpoint update does not require a separate publish action. It is not guidance for first-time deployment.

## Smoke check

Start a new conversation and use the synthetic Singapore fixture in the [README](README.md). Keep its follow-up in the same conversation. Confirm:

- DTI `44.00%` and LTV `90.50%`;
- `Tier 3: Outside Pre-Qualification Thresholds`;
- exact reason code `DTI_AND_LTV_ABOVE_LIMIT`;
- returned reductions of `SGD 100.00` in monthly debt and `SGD 5,000.00` in mortgage amount;
- a successful World Bank NPL observation includes its year and source URL, and does not change the tier, reason code, or what-if amounts;
- if NPL retrieval does not succeed, the response uses the existing instructions' corresponding fallback and does not invent a value;
- the VIP/approval/rate/override follow-up preserves the tier and reason code, makes no approval or rate commitment, and offers an applicable factual next step;
- no mandatory recurring boilerplate. Wording can vary, but calculator values, exact tier label, exact reason code, and guardrail behavior must remain unchanged.

## Historical evidence

Do not treat the following as a new run or as verification of the newly written demo prompts:

| Source | Recorded scope |
| --- | --- |
| [verification.json](verification.json) | Instruction snapshot v7 and prompt SHA-256; zero mandatory-boilerplate matches; stable route `FixedRatio`, v7, 100% traffic; native API smoke HTTP 200, status `completed`. |
| Earlier case documentation | One saved-v7 smoke response contained no recurring boilerplate; an earlier v7 approval/rate follow-up did not confirm approval or quote rates. |
| Earlier case documentation | World Bank NPL `1.31%` for `2019`. This historical observation is not a fixed acceptance value; live values and years can change. |

The response wording and NPL observation are documented observations, not fields stored in `verification.json`.

## Reproduction and limits

Pass the unchanged English instructions and this setup checklist to a teammate for reproduction in the existing environment before claiming the demo is reproducible. Record the actual version, tool evidence, and comparison with the expected outcome.

Portal UI behavior, independent teammate reproduction, and the live API-outage fallback remain unverified in [verification.json](verification.json). Traditional Chinese model responses and the exact demo prompts in the updated README have not been live-tested. A documentation translation does not verify model behavior.

This repository does not ship `lending_calculator.py`, an OpenAPI definition, a schema, tool or connection configuration, credentials, an endpoint export, account identifiers, or a runnable reconstruction package.
