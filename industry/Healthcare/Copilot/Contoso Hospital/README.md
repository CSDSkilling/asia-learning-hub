# An Operation Manager's Copilot Journey

Contoso Hospital (a fictional hospital) is receiving more complaints from patients who are told in the morning that they can go home, but leave only in the evening.

**The patient journey**

Admission → Treatment → Discharge advised → Discharge summary → Bill and dues clearance → Discharge slip → Slip shown at exit → Patient feedback

**Meet the patient**

Mr. Ravi Kumar (fictional) is admitted for a planned procedure. At 9:00 AM on the third day, his doctor says he can go home. His discharge summary is ready late, the insurance approval is pending and the final bill is revised once. He receives his discharge slip at 5:30 PM, shows it at the exit and leaves. His feedback: *"The treatment was good, but going home took the whole day."*

**The challenge**

The Operations Manager has been asked to present an improvement plan to the Hospital Director. The goal is for patients to leave within **3 hours** of discharge being advised.

To do this, the manager needs to bring together:
- Time taken at each discharge step
- Patient ratings and comments
- The current discharge process
- Input from Nursing, Doctors, Billing, Pharmacy, the Insurance desk and Security

The manager uses Microsoft Copilot across Chat, Excel, Word, PowerPoint, Outlook and Teams.


## Demo files
Place these files in a `data-files` folder:
- **Word (Chat, Word):** `Discharge_Process_SOP.docx`, `Patient_Feedback_Report.docx`, `Related_Emails.docx`
- **Excel:** `Contoso_Discharge_Feedback_Demo.xlsx`
- **Teams fallback:** `Teams_Meeting_Transcript.docx`

## Demo journey: pain points and how Copilot helps
| **Stage** | **Pain point** | **How Copilot helps** | **Business benefit** |
|-----------|----------------|-----------------------|----------------------|
| 1. Understand (Chat) | Information is spread across the SOP, feedback and emails | Summarizes the problem with sources | Less manual searching |
| 2. Analyze (Excel) | Hard to see which step causes the delay | Finds delays and links them to ratings | Focus on the right fix |
| 3. Recommend (Word) | Findings must become a plan | Drafts the improvement plan | Faster documentation |
| 4. Present (PowerPoint) | The Director needs the story, not the detail | Turns the plan into slides | Quicker decisions |
| 5. Communicate (Outlook) | Several teams must act | Drafts team requests and patient replies | Clear, consistent messages |
| 6. Align (Teams) | Actions get lost after meetings | Lists decisions, owners and dates | Better follow-through |

## Stage 1 - Understand the problem in Copilot Chat
Attach the three Word files `Discharge_Process_SOP.docx`, `Patient_Feedback_Report.docx`, `Related_Emails.docx` and run:

- **Situation summary**
>Summarize why discharges are delayed and why patients are unhappy. Cite the source files.

- **Patient journey**
>Show the discharge journey as a table with each step, the team responsible and the common delays.

## Stage 2 - Analyze the discharge data in Excel
Open **Contoso_Discharge_Feedback_Demo.xlsx** (sheet **Discharges**).

Suggested columns: Patient_ID, Ward, Payment_Type, Advised_Time, Summary_Ready_Time, Dues_Cleared_Time, Slip_Issued_Time, Exit_Time, Rating (1-5), Comment.

### Use case 1: Check the data
>Check this table for missing values, duplicates and wrong times. List the issues without changing the data.

### Use case 2: Find the delays
>Add a column for total discharge hours from Advised_Time to Exit_Time. Highlight values above 3 hours.

>Show the average time taken at each step in a chart. Which step is the slowest?

### Use case 3: Link delays to feedback
>Compare average rating for discharges within 3 hours and above 3 hours.

>Group the comments into themes and count each theme.

## Stage 3 - Create the improvement plan in Word
Attach the SOP, feedback report and Excel file.

- **Create draft**
>Draft a two-page discharge improvement plan with: problem, evidence, root causes, actions, owners and success measures.

Save the file as "**Contoso Discharge Improvement Plan.docx**".

- **Refine**
>Make this easy for senior management to read. Add a summary of under 100 words at the top.

## Stage 4 - Create the presentation in PowerPoint
Attach the improvement plan.

- **Create draft**
>Create a six-slide presentation: problem, patient journey, delay causes, patient feedback, action plan, next steps.

- **Refine**
>Add a visual timeline of the discharge journey and highlight the slowest step.

## Stage 5 - Communicate in Outlook
- **Email the teams** (attach the plan)
>Draft an email to Nursing, Doctors, Billing, Pharmacy, Insurance desk and Security. State one action for each team, under 150 words.

- **Reply to the patient** (open Mr. Kumar's complaint, found in `Related_Emails.docx`; send it to yourself before the demo)
>Draft a polite reply that apologizes for the wait and explains what we are improving. Do not promise anything not in the plan.

## Stage 6 - Align and follow through in Teams
Hold a short meeting with transcription on, or use `Teams_Meeting_Transcript.docx` as a fallback.

- **Meeting recap**
>Summarize the decisions and list action items with owners and due dates.

- **Open issues**
>What concerns were raised, and which are still unresolved?

## Final demo outcome
By the end of the story, the manager has produced:
- A summary of the problem
- An analysis of delays and patient feedback
- An improvement plan in Word
- A six-slide presentation
- A team email and a patient reply
- A list of decisions, owners and actions

> Copilot output varies between runs, so review each result. Available features depend on your Microsoft 365 Copilot license and tenant settings.
