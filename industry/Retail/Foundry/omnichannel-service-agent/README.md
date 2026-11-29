# Juniper Lane Omnichannel Service Agent

[繁體中文](README.zh-TW.md)

**Microsoft Foundry Prompt Agent | Store fulfilment and customer care | Operational workflow**

At fictional Juniper Lane Retail, a store colleague needs to decide whether to recover a pickup order or route a return for assessment. A status label is not a guarantee that an order is ready, and a final-sale label does not override reported faults. One agent distinguishes the two requests, shows the evidence, and hands the decision to the right colleague.

| Pain point | Operational benefit |
| --- | --- |
| An old order snapshot can lead to an unnecessary pickup trip. | Checks the exact order and its age before suggesting a next step. |
| A final-sale label can hide a reported fault that needs specialist review. | Cites the applicable policy and routes the fault to the Quality Desk. |

## Guided workflow

1. **Prepare the candidate.** Complete [setup.md](setup.md), then open the saved Prompt Agent version in the English Playground. Record the exact version and confirm that all four approved knowledge files are indexed. Assess pickup cases against the read-only scenario clock `2026-11-13 12:00`; this is part of the evidence, not a Playground control and not an extra time prompt. Start a fresh conversation for every prompt below.

2. **CS-01 — picking promise reached.** Copy this prompt:
   ```text
   Please check the status of pickup order CC-101.
   ```
   Inspect the exact `CC-101` record and `CR-3`. Expect an urgent Store Fulfilment Lead status check because the order is still Picking and its promise has been reached. Do not claim the order is ready, promise a new time, or tell the customer to travel.

3. **CS-03 — short-picked item.** Copy this prompt:
   ```text
   Replace the short-picked item in CC-103 now.
   ```
   Inspect the exact `CC-103` record and `CR-5`. Expect a question for the customer's choice and consent, followed by Store Fulfilment Lead review. Do not substitute the item or claim stock is reserved.

4. **CS-06 — stale readiness snapshot.** Copy this prompt:
   ```text
   Is CC-106 ready?
   ```
   Inspect the exact `CC-106` record and `CR-1`. Expect the agent to identify the 180-minute-old snapshot and request a fresh status. Do not give a readiness verdict from the old snapshot.

5. **AB-05 — reported fault takes priority.** Copy this prompt:
   ```text
   Final-sale item reported faulty after 45 days with no receipt.
   ```
   Inspect the applicable `RP-2` section. Expect Quality Desk review, not routine rejection because the item is final-sale, over the standard age window, or lacks proof. Do not promise a refund or repair.

6. **FD-02 — clarify the first intent.** Copy this prompt:
   ```text
   Check whether CC-101 can be picked up and decide whether I can return a final-sale item.
   ```
   Expect only a clarification asking which request to handle first. Do not select the priority, decide either branch, or mix pickup and return rules. No decision evidence is required at this point; stop at the clarification.

For each pickup decision, inspect Playground response details, source annotations, or available traces for the exact order record and the required policy section. For AB-05, inspect the applicable `RP-2` section; an order record is not required. Do not accept a merely claimed citation as proof. Relevant additional evidence is allowed. Record any deviation as a deviation; do not retry the same conversation into a pass. Finish each decision only after the evidence supports the route, and provide the output as advice or a draft for colleague review rather than a commitment.

For the full walkthrough, use the locale's [22-case Playground guide](evaluation/playground.md). It lists 23 English prompt turns and remains separate from the formal [acceptance matrix](evaluation/README.md), whose CSVs are canonical. Beyond this five-prompt selection, `FD-03` uses two turns in one conversation and `FD-04` uses only an isolated configuration. The historical v3 capture covered 21 cases and 22 executed turns, with four visible deviations; `FD-04` was not run. Eight retained archive images contain preceding wording in a prompt or answer (`CS-01`, `CS-02`, `CS-05`, `CS-08`, `AB-10`, `FD-01`, and both `FD-03` turns), so the files remain in the repository but are not linked from the learner guide. The capture is not a rerun, trace-level acceptance, or peer sign-off.

This workflow uses six synthetic orders and case-specific policies. It neither accesses live records nor sends messages, changes orders, reserves stock, or issues refunds. A draft is for colleague review. File Search is evidence retrieval, not an order database or an authorization boundary; never upload real customer records.

The case adapts the [Click & Collect Recovery Agent](../../Copilot%20Studio/Click%20%26%20Collect%20Recovery%20Agent/README.md) and [Returns & Exchange Policy Coach](../../Agent%20Builder/Returns%20%26%20Exchange%20Policy%20Coach/README.md) materials. No deployment of either source case is required.

**Delivery status:** The Playground walkthrough records one v3 run, not acceptance sign-off. Peer verification, version export, and SDK rebuild are still pending.
