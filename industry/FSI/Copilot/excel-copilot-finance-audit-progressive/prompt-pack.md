**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/prompt-pack.md) · [繁體中文](./locales/zh-TW/prompt-pack.md) · [日本語](./locales/ja/prompt-pack.md) · [한국어](./locales/ko/prompt-pack.md)

# Excel Copilot finance-audit progressive prompt pack

Use with the [README](./README.md), [lab](./lab.md), and [instructor guide](./instructor-guide.md).

## 1. Stage 1 — Understand the workbook (Prompt)

- **Where:** `General_Ledger`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Summarise the General_Ledger table in 5 bullet points for a new audit team member: date range, total rows, breakdown by Source and Entity, and any data quirks such as negative amounts or text timestamps.
```

## 2. Stage 1 — Understand the workbook (Follow-up)

- **Where:** `General_Ledger`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Which columns in this table could help us spot unusual manual journals, and which other sheets in this workbook hold reference data? Do not open or read Trainer_Answer_Key.
```

## 3. Stage 2 — Basic editing: Highlight, filter and sort (Prompt)

- **Where:** `General_Ledger` — `Local Amount`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Highlight cells in Local Amount that are greater than 50,000 or less than -50,000 in light red fill with dark red text.
```

## 4. Stage 2 — Basic editing: Highlight, filter and sort (Follow-up)

- **Where:** `General_Ledger`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Filter the table to show only Source = Manual and sort by Local Amount from largest to smallest. Then list the top 3 positive Manual entries and the most negative Manual entry.
```

- **State:** Clear the filters and restore the `Journal ID` sort to A→Z before Stage 3.

## 5. Stage 3 — Formula flags and formula explanation (Prompt)

- **Where:** `General_Ledger`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Add a column called Self_Approved that shows Yes when Prepared By equals Approved By, and a column called Late_Posting that shows Yes when Posting Time is after 20:00.
```

## 6. Stage 3 — Formula flags and formula explanation (Follow-up 1)

- **Where:** `General_Ledger`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
How many Manual journals are both self-approved and posted late? List them with Journal ID, Description and Local Amount.
```

## 7. Stage 3 — Formula flags and formula explanation (Follow-up 2)

- **Where:** `General_Ledger` — `Late_Posting`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Explain the formula in the Late_Posting column step by step, and verify what it returns when Posting Time is text equal to 20:00 (such as JRN-001658).
```

- **State:** Clear the filters after Stage 3.

## 8. Stage 4 — Visualise patterns: PivotTable and chart (Prompt)

- **Where:** `General_Ledger`; create a PivotTable on a new sheet
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Create a PivotTable on a new sheet from GeneralLedgerTable showing Posting Date grouped by Month in rows, Source in columns, and both Count of Journal ID and Sum of Local Amount as values.
```

## 9. Stage 4 — Visualise patterns: PivotTable and chart (Follow-up)

- **Where:** The new PivotTable sheet
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Create a chart showing monthly Count of Manual journals and explain which month stands out most in the PivotTable.
```

## 10. Stage 5 — Hunt for exceptions and check vendors (Prompt)

- **Where:** `General_Ledger`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)
- **State:** Switch back to `General_Ledger` before Stage 5.

```text
Find journal entries that look unusual: the same amount posted to the same vendor on the same posting date, amounts just below SGD 25,000, and round-number manual entries in December. Explain why each one is unusual.
```

## 11. Stage 5 — Hunt for exceptions and check vendors (Follow-up)

- **Where:** `General_Ledger` and `Vendors`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Look up each Vendor ID in the Vendors sheet and flag journal entries linked to vendors that are Dormant or a Related Party.
```

## 12. Stage 6 — Prioritise Top 5 and review (Prompt)

- **Where:** `General_Ledger` and `Audit_Findings`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Summarise my top 5 exceptions by priority with Journal ID, amount, why it is unusual and the evidence we should request.
```

- **State:** Copy the Top 5 to `Audit_Findings` manually before opening `Trainer_Answer_Key`.

## 13. Optional extension A — Advanced analysis with Python in Excel (Prompt)

- **Where:** `General_Ledger`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)
- **State:** Switch back to `General_Ledger` before Optional A.

```text
Using Python in Excel on GeneralLedgerTable, analyse Posting Time by hour and Source (plot a chart), and check FX Rate consistency for each Currency to flag any outliers.
```

## 14. Optional extension B — Expenses duplicates (Prompt)

- **Where:** `Expenses`
- **File:** [`04_Audit_Analytics.xlsx`](./data-files/04_Audit_Analytics.xlsx)

```text
Find duplicate claims and claims where Approver equals Employee ID (self-approval flags).
```

## 15. Optional extension C — Corporate tax review: Tax_Adjustments (Prompt)

- **Where:** `Tax_Adjustments`
- **File:** [`05_Corporate_Tax_Computation.xlsx`](./data-files/05_Corporate_Tax_Computation.xlsx)
- **State:** Open `05_Corporate_Tax_Computation.xlsx` only at Optional C.

```text
Act as an audit senior. In the Tax_Adjustments sheet, list the items whose Evidence Status is not Provided, with the evidence still needed and the row each comes from. Say these are training assumptions, not tax advice.
```

## 16. Optional extension C — Corporate tax review: Review_Summary (Prompt)

- **Where:** `Review_Summary`
- **File:** [`05_Corporate_Tax_Computation.xlsx`](./data-files/05_Corporate_Tax_Computation.xlsx)

```text
Act as an audit senior. In Review_Summary, draft a conclusion and next action for each area, naming the evidence still needed. No tax opinion: these are training assumptions.
```

- **State:** `Tax_Computation` is a manual trace; it has no Copilot prompt.

Copilot proposes; the team verifies. Training exercise only, not audit or tax advice.
