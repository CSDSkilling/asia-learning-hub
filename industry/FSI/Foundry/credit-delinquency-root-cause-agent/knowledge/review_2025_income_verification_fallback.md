# Past Review: Income Verification Fallback

Contoso Bank closed-incident record. Incident year: 2025. Product and channel: Digital Unsecured Personal Loan.

## Summary

The 2025 Digital Personal Loan portfolio showed an early-delinquency increase after a decision-engine change increased the share of applications using `stated_fallback` rather than payroll or bank verification. This closed case is a guide for checks in a comparable incident, not proof of another period's cause.

## Symptom

The 90-day early-delinquency monitor moved above its alert threshold for two consecutive weekly cohorts. Payroll-verified applications remained near the prior baseline, while applications that followed the stated-income fallback path deteriorated faster.

## Investigation

- Engineers compared the before-and-after decision-engine configuration and found that a timeout path had changed from fail-closed to fail-open for the income-verification service.
- The vendor logs showed repeated payroll and bank verification timeouts. The change allowed affected low-ticket applications to continue without verified income after a stated-income check and a fixed loan cap.
- Operations reviewed the fallback key-risk-indicator dashboard. The share of `stated_fallback` loans had crossed the 10% risk-monitoring guardrail, but the routing alert was not escalated before the weekly credit review.
- Credit Risk sampled affected files, re-verified income, and compared matched applications that used payroll or bank verification. The re-verification results and the timeout sequence supported the fallback mechanism.
- Teams reviewed the loan caps and monitored default-reason codes. The evidence supported a verification-control failure rather than a change to the underlying credit-score cut-off.

## Root cause

A decision-engine change incorrectly configured the income-verification timeout path to fail open. The affected applications could proceed under a stated-income exception without the expected verification control, and the limit breach was not escalated promptly.

## Corrective action

Contoso Bank restored the approved fail-closed rule, reinstated the loan cap, and blocked new high-value fallback exceptions. Operations added an automated fallback-share alert, linked vendor timeout logs to the credit key-risk indicators, and added sampled post-approval income re-verification.

## Lessons

Check decision-engine change tickets, vendor timeout and fail-open logs, fallback-share monitoring, and sampled source-of-income evidence before changing credit-score or DTI policy. A high fallback share and a similar delinquency pattern can guide the investigation but cannot establish the cause of another vintage without current evidence.
