# Past Review: Co-brand Card Synthetic-Identity Ring

Contoso Bank closed-incident record. Incident year: 2024. Product and channel: Co-brand Credit Card, Digital.

## Summary

A co-brand promotional-code campaign was targeted by a synthetic-identity ring. A cluster of card accounts never made a first payment, linking the loss event to a fraud mechanism distinct from income-verification failures.

## Symptom

Early card delinquency increased during the promotion. The affected accounts shared a high concentration of never-paid first cycles and disputed merchant activity soon after opening.

## Investigation

- Fraud Operations joined card-application records to shared device, phone, address, and email clusters.
- The linked accounts repeatedly used one co-brand promotion and supplied synthetic identities that passed the promotion's minimum checks.
- Payment reason-code review separated never-paid applications from borrowers experiencing repayment difficulty. Shared device and identity links were concentrated in the never-paid cluster.
- Comparable card applications outside the linked identities, including other campaign accounts, did not show the same first-cycle loss pattern.
- The investigation found no evidence of an income-verification timeout or stated-income fallback because that control did not exist in the card product at issue.

## Root cause

A coordinated synthetic-identity ring exploited the co-brand promotion with shared identity and device attributes. The promotion controls did not detect the linked never-paid cluster before account opening.

## Corrective action

Fraud Operations blocked the linked identities, suspended the affected promotion rules, and added device, contact, and identity-link checks before account opening. Card Risk added first-payment fraud reason codes to its daily monitoring.

## Lessons

Match a precedent by product, control path, defect mechanism, and available evidence rather than by the presence of a campaign. A card-fraud finding does not prove fraud in a different product or period. It does justify checking default-reason codes and device or contact linkages when those fields are missing.
