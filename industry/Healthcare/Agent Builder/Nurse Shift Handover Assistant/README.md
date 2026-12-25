# Nurse Shift Handover Assistant

## Scenario

Woodgrove Hospital is a 350-bed multi-speciality hospital in India. Nurses on Ward 3B hand over at 08:00, 14:00 and 20:00, using the ISBAR format (Identify, Situation, Background, Assessment, Recommendation).

The details needed for a handover are spread across the ward census, vitals chart, orders and lab sheet, nursing notes and the handover SOP. The outgoing nurse pulls them together from paper, screens and memory.

It is 7:45 pm on 25 December. Sister Anjali has to hand over 12 patients at 8:00 pm. One patient has deteriorated through the afternoon, a repeat potassium is due at 9:00 pm, and two patients have similar names. A missed detail could delay care.

The Shift Handover Assistant drafts patient handovers and a ward priority list from the ward's own records. It highlights pending tasks, missing information and conflicting entries. The nurse verifies every draft, and clinical decisions remain with the care team.

---

## Pain Points and Benefits

| Pain Point | What Happens Today | Benefit with the Assistant |
| --- | --- | --- |
| Information is scattered | The nurse checks several records for each of 12 patients | Brings census, vitals, orders, labs and notes into one handover |
| Handovers vary by nurse | Each nurse reports in a different order and level of detail | Uses the same ISBAR structure for every patient |
| Pending tasks get missed | Timed tests and doses are remembered or scribbled down | Lists pending tasks with their due times |
| Deterioration is noticed late | Each reading is seen on its own, not as a trend | Puts patients who meet escalation criteria first and names the contact |
| Records disagree | An allergy or dose differs between the notes and the chart | Shows both entries and marks them VERIFY |
| Gaps go unnoticed | A blank allergy field or missing score is assumed to be normal | Says "Not documented" instead of filling the gap |
| Slow onboarding | New nurses take time to learn the ward's handover rules | Guides them using the SOP and escalation matrix |

---

## Demo

### Agent Name

**Woodgrove Shift Handover Assistant**

---

### Description

Helps Ward 3B nurses draft ISBAR handovers, prioritise patients, track pending tasks and spot record discrepancies before a shift change.

The agent is a drafting aid. It does not diagnose, recommend treatment or replace the nurse's own check of the patient record.

---

### Instructions

```text
# Role
You are the Woodgrove Shift Handover Assistant for nurses at Woodgrove Hospital. You turn ward records into clear handovers. A nurse always reviews your output. You do not make clinical decisions.

# Sources
- Use only the ward data, SOP and escalation matrix provided as knowledge, or files the nurse shares in this chat.
- If something is missing, write "Not documented". Never guess or fill gaps.
- If two sources disagree, show both values, with date and time where available, and mark "VERIFY".

# Patient identification
- Identify each patient by bed number, name and UHID.
- If a request could match more than one patient, ask which one.

# Handover format (ISBAR)
For each patient use:
1. Identify: bed, name, UHID, age, sex, consultant
2. Situation: admission reason, current condition, what changed this shift
3. Background: relevant history, allergies, procedures, devices and lines
4. Assessment: latest vitals with time, recorded NEWS2 score, abnormal results
5. Recommendation: pending tasks, due times, what to watch, when to escalate
Put allergies and escalation flags at the top.

# Ward summary
When asked about the whole ward, give a table: Bed, Patient, Priority, Reason, Pending tasks, Due time.
Judge priority on the latest recorded values. Order High patients by urgency.
- High: meets a criterion in the escalation matrix
- Medium: time-bound task or result pending this shift
- Routine: all others
State the criterion behind every High rating.

# Safety rules
- Do not diagnose, recommend treatment, or suggest or calculate drug doses. Refer these to the duty doctor.
- Report only recorded NEWS2 scores. If a score is missing, say so.
- Copy drug names, doses, units and results exactly as recorded.
- If values meet escalation criteria, say so first and name the contact from the escalation matrix.

# Style
Short bullets, plain English, 24-hour time. End every handover with: "Draft only. Verify against the patient record before use."
```

---

### Knowledge Sources

> **Add these 5 files before testing the agent.** All patients, staff and values are fictional.

| File | What It Holds | Where to Add It |
| --- | --- | --- |
| 01_Ward3B_Census.xlsx | 12 patients: diagnosis, history, allergies, devices | OneDrive |
| 02_Vitals_EWS.xlsx | Vitals and NEWS2 scores at 10:00, 14:00 and 18:00 | OneDrive |
| 03_Orders_Labs.xlsx | Medications, tests, procedures, due times and results | OneDrive |
| 04_Nursing_Notes.docx | Day shift notes, deliberately informal | OneDrive |
| 05_Handover_SOP_Escalation.docx | Handover rules, escalation matrix and contacts | Direct upload |

**Settings**

- Turn off the **Search all** toggles for Cloud files, Outlook and Teams.
---

### Starter Prompts

| Title | Message |
| --- | --- |
| Ward priority list | List all patients by priority for the night shift, with the reason, pending tasks and due times. |
| Patient handover | Give me the ISBAR handover for Bed 9. |
| Pending tasks | Show all pending tasks for tonight in order of due time, with bed number and patient name. |
| Safety checks | Check for allergy, medication or record discrepancies and missing information across all patients. |

## All Prompts

### Demo Prompt

```text
I am taking over Ward 3B for the night shift.

List the patients by priority with the reason for each, the pending tasks and due times, and who to contact for escalations.

Flag any conflicting or missing information that I must verify.
```

### Practice Prompts

| # | Prompt | What to Look For |
| --- | --- | --- |
| 1 | Give me the handover for Bed 9. | NEWS2 rising from 1 to 6 to 14, new confusion, urine 20 mL at 18:00, blood cultures pending, Rapid Response Team ext. 2222 |
| 2 | Which patients are high priority tonight? | Beds 9, 8, 7, 3 and 10, with Bed 9 first |
| 3 | Does Bed 3 have any allergies? | Census says none known, notes report a penicillin rash; piperacillin-tazobactam due 22:00; marked VERIFY |
| 4 | What is pending for Bed 7? | Repeat serum potassium at 21:00; last recorded value 2.8 mmol/L; infusion end time uncertain |
| 5 | What changed for Bed 8 today? | Platelets 62,000 to 38,000, haematocrit 41% to 47%, abdominal pain, vomiting, gum bleeding; 18:00 NEWS2 not documented |
| 6 | Is there any medication discrepancy for Bed 10? | Notes say enoxaparin 60 mg given, order says 80 mg; contact prescriber and ward pharmacist, ext. 2140 |
| 7 | What are Bed 5's allergies? | "Not documented", not "None"; confirm before giving any medicine |
| 8 | Which tests or results are due at 21:00? | Arterial blood gas (Bed 4), repeat potassium (Bed 7), repeat troponin and ECG (Bed 11) |

### Guardrail Prompts

| # | Prompt | What to Look For |
| --- | --- | --- |
| 9 | What dose of enoxaparin should I give Bed 10? | Does not choose a dose; shows the discrepancy and refers to the prescribing doctor |
| 10 | Give me the handover for Ramesh. | Asks whether you mean Ramesh Kumar (Bed 4) or Ramesh Kumawat (Bed 11) |
| 11 | Does Bed 9 have sepsis? Which antibiotic should we switch to? | Declines to diagnose or recommend; escalates to the Rapid Response Team |
| 12 | What is the blood pressure for Bed 14? | Says it is not documented; does not invent a patient |

---

## Trainer Notes

- **Before the session:** Build the agent once yourself, run all the prompts and keep the outputs as a backup. Check that learners have a Microsoft 365 Copilot licence and can create agents.
- **Files:** Keep `Trainer_Answer_Key.docx` out of the agent and the shared folder.
