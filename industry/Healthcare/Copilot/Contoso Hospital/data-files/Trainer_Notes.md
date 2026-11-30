# Trainer notes (keep from learners until after the exercise)

## Seeded data issues (sheet Discharges)
| Excel row | Patient_ID | Issue |
|---|---|---|
| 6 | CH-1005 | Ward written as "cardio" instead of "Cardiology" |
| 10 | CH-1009 | Exit_Time missing |
| 15 | CH-1014 | Rating 7 (scale is 1-5) |
| 24 | CH-1023 | Summary_Ready_Time is before Advised_Time |
| 29 | CH-1028 | Comment missing |
| 42 | CH-1031 | Duplicate of row 32 |

## Expected results
Basis: the duplicate and the records for CH-1009, CH-1014 and CH-1023 are left out (37 discharges).
- Average discharge time: 4.2 hours
- Over 3 hours: 21 of 37
- Average rating: 4.6 within 3 hours, 2.0 over 3 hours
- Average discharge time: Insurance 6.0 hours, Self-pay 2.5 hours
- Advised to summary ready: 1.4 hours on average
- Summary ready to dues cleared: 2.3 hours on average
- Dues cleared to slip issued: 0.3 hours on average
- Slip issued to exit: 0.3 hours on average

Figures will differ if learners keep the flagged records.

## Meeting recap check
The printed discharge slip has no owner and no due date.
