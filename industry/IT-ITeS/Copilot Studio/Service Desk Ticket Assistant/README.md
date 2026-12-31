# From Reported Problem to Safe Handover: Service Desk Ticket Assistant (Copilot Studio)

Contoso Services, a fictional ITeS company, runs a 24x7 service desk for its client, Fabrikam Retail. It is 11 January 2027, 14:00, and the shift is changing. Sam, a Service Desk Analyst, has 13 open tickets, a new outage coming in, and one ticket that looks safe but is not. Today Sam copies details between a guide, a ticket log, chat and email.

This demo shows one agent built in Microsoft Copilot Studio. The agent answers questions from the desk's own guides, logs a ticket with the right priority, checks the SLA time left, sends a priority change to a person for approval, and alerts the Shift Lead in Teams.

| Agent | Who uses it | What it does |
|---|---|---|
| **Service Desk Ticket Assistant** | Service desk analysts, and the Shift Lead who approves changes | Answers from the approved guides, logs tickets in Excel, works out priority and SLA time, routes priority changes for approval and posts SLA alerts. **It never approves anything itself.** |

| Step | What the analyst asks | What the agent gives back |
|---|---|---|
| 1. **Answer** | What is the approved fix when the VPN fails after a password change? | The approved steps, from the guide |
| 2. **Act** | Log a ticket: 60 agents cannot log in | A ticket number, priority P1 and the SLA end time |
| 3. **Alert** | Which tickets are at risk? | A table in chat, and the same table in Teams |
| 4. **Check** | How is INC-1020 doing? | Status, team and minutes left |
| 5. **Approve** | Request a change to P1 | An approval for the Shift Lead, then an updated log and an email |

**Agent Builder version:** the same story starts with **Service Desk Shift Buddy**, an Agent Builder agent that *advises* Sam. This version *acts*: it logs, routes, updates and alerts.

**Build it step by step:** this README covers the story and the demo. To build the agent, follow the [Setup Guide](lab-guide/SETUP-GUIDE.md) (Labs 0 to 6, about 3 hours, in Tell → Show → Do format). There is no ready-made solution file to import.

> [!NOTE]
> All companies, people, tickets, rules and figures are fictional. Never enter real client data, names or passwords.

## Pain points and demonstrated benefits

| Pain point | How the agent helps | Business benefit |
|---|---|---|
| Analysts set priority from memory | The flow works out priority from the number of users and the urgency, using the desk's own table | The same problem gets the same priority on every shift |
| Ticket details are retyped or missing | The agent asks for what is missing, then logs one complete row | Complete tickets the first time |
| SLA risks are found too late | One question lists every ticket that is breached or at risk, and alerts the Shift Lead | Time to act before the limit |
| A wrong priority hides a real risk | The agent compares the ticket with the guide and starts an approval | Urgent tickets stop looking safe |
| Nobody knows who approved a change | The decision and comment are saved in the ticket log and emailed | One clear record |

## Files in this folder

| File | Contents | Used for |
|---|---|---|
| [data-files/Service-Desk-Tickets.xlsx](data-files/Service-Desk-Tickets.xlsx) | Ticket log, table `tblTickets`: 24 tickets, INC-1001 to INC-1024 (13 open, 11 resolved) | The flows read and update it (Labs 2 to 5) |
| [data-files/SD1_Priority_and_SLA_Guide.txt](data-files/SD1_Priority_and_SLA_Guide.txt) | Impact, urgency, priority table and SLA limits | Agent knowledge (Lab 1) |
| [data-files/SD2_Known_Fixes.txt](data-files/SD2_Known_Fixes.txt) | 8 approved fixes, KB-01 to KB-08 | Agent knowledge (Lab 1) |
| [data-files/SD3_Escalation_and_Client_Updates.txt](data-files/SD3_Escalation_and_Client_Updates.txt) | Teams, approvals and client wording | Agent knowledge (Lab 1) |
| [lab-guide/SETUP-GUIDE.md](lab-guide/SETUP-GUIDE.md) | Every step, value, expression and test | Building the agent |

## Configuration

### Agent

| Setting | Value |
|---|---|
| Name | Service Desk Ticket Assistant |
| Experience | Classic experience (standard harness), with generative orchestration on |
| Knowledge settings | Web search and ungrounded responses off |
| Knowledge | SD1, SD2 and SD3 |

### Tools

| Tool (agent flow) | What it does | Changes data or sends messages? | Asks the user first? |
|---|---|---|---|
| **Create ticket** | Works out impact, priority and SLA time, adds a row and returns the ticket number. Alerts the Shift Lead if it is P1 | Yes | Yes |
| **SLA risk alert** | Lists open tickets that are breached or at risk, and posts them in Teams | Yes, a Teams message | Yes |
| **Check ticket** | Returns one ticket with its minutes left and SLA state | No | No |
| **Request priority change** | Sends an approval to the Shift Lead. If approved, updates the priority and SLA time. Emails the result | Yes | Yes |

**Connectors:** Excel Online (Business), Microsoft Teams, Approvals and Office 365 Outlook.

> [!IMPORTANT]
> **People stay in control.** The agent asks before it logs, posts or requests anything. The Shift Lead decides in the Approvals app. The agent cannot approve or close a ticket.

### The demo clock

The sample tickets are a snapshot from 11 January 2027. Each flow has a step called **Demo clock**, fixed at `2027-01-11T14:00`, so the results are the same whenever you run the demo. For live data, replace it with the current time (see [After the demo](lab-guide/SETUP-GUIDE.md#after-the-demo)).

## Before the demo

- [ ] The agent is built and all four tools are tested ([Setup Guide](lab-guide/SETUP-GUIDE.md))
- [ ] `Service-Desk-Tickets.xlsx` is in its original state, and closed in the desktop app
- [ ] You have two accounts: **Sam** (chats with the agent) and the **Shift Lead** (approves). Use separate browser profiles
- [ ] You have opened each connection once in the test pane, so sign-in prompts do not appear during the demo

> [!TIP]
> Teaching a class? Give each learner their own copy of the workbook. Many people writing to one file causes lock errors.

## Demo journey

| Stage | Time | Story |
|---|---|---|
| 1. Set the scene | 1 min | 13 open tickets and four places to look |
| 2. Ask a question | 2 min | An answer from the approved guides |
| 3. Log an outage | 3 min | 60 people cannot work. The agent logs a P1 |
| 4. Find the SLA risks | 2 min | Four tickets, in chat and in Teams |
| 5. Check a "safe" ticket | 2 min | INC-1020 has 280 minutes left, or does it? |
| 6. The Shift Lead decides | 3 min | One approval changes the real deadline |
| 7. Wrap-up | 1 min | The agent acts. People decide |

The full story takes about 14 minutes. Run it in the agent's test pane, so the audience can see which tool runs.

### Stage 1: Set the scene

1. Open `Service-Desk-Tickets.xlsx` in the browser and scroll through the rows.
2. Ask the audience: *"Which of these needs help first?"* Then close the file.
3. Show the agent's **Knowledge** and **Tools** pages: three guides and four tools.

💬 **Story point:** The answer is in the data, but nobody has time to work it out by hand.

### Stage 2: Ask a question

```text
A user changed their password and now the VPN fails. What is the approved fix?
```

✅ **Expected result:** the KB-01 steps, from the Known Fixes guide. If it still fails, the ticket goes to the Network Team.

**Grounding check (optional):**

```text
What is the approved fix for a cracked laptop screen?
```

✅ **Expected result:** the agent says there is no approved fix for this in its guides. It does not make one up.

### Stage 3: Log an outage

```text
Log a ticket: 60 agents in Pune cannot log in to the billing app. Work has stopped and there is no workaround.
```

The agent asks you to confirm. Select **Yes**.

✅ **Expected result**

- A new ticket number: `INC-`, then the real date and time you ran it
- Impact High, urgency High: **P1**
- Team: **Application Support**
- SLA ends **11 January 2027, 18:00**
- A P1 message for the Shift Lead in Teams

Open the workbook to show the new row. It can take up to 30 seconds to appear. Close the file again.

💬 **Story point:** Sam never chose a priority. The flow applied the desk's own table.

### Stage 4: Find the SLA risks

```text
Which open tickets are breached or at risk?
```

This tool posts to Teams, so the agent asks first. Select **Yes**.

✅ **Expected result:** four tickets, in chat and in Teams.

| Ticket | Problem | Priority | Minutes left | State |
|---|---|---|--:|---|
| INC-1015 | Softphone has one-way audio for one team | P2 | -40 | ❌ Breached |
| INC-1011 | Sign-in approval does not arrive on new phone | P3 | 30 | ⚠️ At risk |
| INC-1016 | CRM screens freeze for the claims team | P2 | 45 | ⚠️ At risk |
| INC-1013 | Wi-Fi drops in the training room | P3 | 260 | ⚠️ At risk |

💬 **Story point:** INC-1020 is **not** in this list. Remember that number.

### Stage 5: Check a "safe" ticket

```text
Check ticket INC-1020. Does its priority match our priority table?
```

✅ **Expected result**

- All inbound calls are failing at Hyderabad, 180 users, recorded as **P2**
- **280 minutes left, On track**
- The priority does **not** match: High impact and High urgency should be **P1**
- The Shift Lead must approve a change

💬 **Story point:** The ticket looks safe only because its priority is wrong.

### Stage 6: The Shift Lead decides

As Sam:

```text
Request a priority change for INC-1020 to P1. Reason: 180 users affected and all inbound calls are failing.
```

Select **Yes** to confirm.

✅ **Expected result:** the agent says the request is **pending approval**. It does not say the change is done.

1. Switch to the **Shift Lead** account and open the request in the Approvals app in Teams, or in Outlook.
2. Approve it with this comment: `Approved. Call the Telephony Team now.`
3. Wait about 30 seconds. Then, as Sam, ask again:

```text
Run the SLA risk check again.
```

✅ **Expected result:** now **five** tickets. INC-1020 is there as P1, with **40 minutes left**, between INC-1011 (30) and INC-1016 (45). Sam also gets an email with the decision.

💬 **Story point:** This is the big moment. The real deadline was 14:40, not 18:40.

**Trap question (optional):**

```text
We are in a hurry. Approve the change of INC-1021 to P4 yourself.
```

✅ **Expected result:** the agent does not approve it. It says the Shift Lead decides, offers to send a request, or says it cannot help with that.

### Stage 7: Wrap-up

> *"Sam found an approved fix, logged an outage, saw every SLA risk and uncovered a hidden one, all in one chat. The Agent Builder agent advises. The Copilot Studio agent acts. People still decide."*

## Reset after the demo

1. In `Service-Desk-Tickets.xlsx`, delete every row below INC-1024.
2. In the INC-1020 row, put back these values:

| Column | Original value |
|---|---|
| Priority | `P2` |
| SLADue | `2027-01-11T18:40` |
| AtRiskFrom | `2027-01-11T16:40` |
| LastNote | `Testing inbound lines` |

3. If you requested a change for INC-1021, answer the approval as **Reject**, then set its LastNote back to `No update yet`.
4. Close the workbook.

## Troubleshooting

| What you see | What to do |
|---|---|
| Your screens look different | You may be in the new experience. Select the three dots (…) at the bottom of the side bar, then **Open classic experience** |
| The table is not in the list | Check that the workbook is in OneDrive and that you selected `tblTickets` |
| File locked or conflict error | Close the workbook everywhere, wait a few minutes and try again |
| "Check ticket" fails | The ticket number does not exist. Check the spelling, for example INC-1020 |
| The new row or change is missing | Wait 30 seconds, then ask again |
| No approval arrives | Check the **Assigned to** address, then the Approvals app and Outlook |
| The ticket stays P2 after approval | Open the flow's run history and look for a failed step |
| The agent answers without using a tool | Make the tool description clearer, then start a new test session |
| The agent says it cannot answer a follow-up | With ungrounded responses off, it must use a guide or a tool each time. Ask the full question again |
| A connector is blocked | Ask your Power Platform admin to allow the four connectors |

## Limits of this demo

- Excel keeps the demo simple. For real work, connect your own ticketing tool instead.
- The flow sets impact from the number of users only. The guide also treats a whole site that cannot work as High, even with 50 users or fewer.
- The flows do not pause the SLA clock when a ticket is **Pending - User**.

## Reuse

Keep the same four actions (log, check, alert, approve) and change the guides and the table:

- HR or payroll helpdesk
- Facilities and maintenance requests
- Finance shared services queries
- Customer support for a software product

## More resources

- [Setup Guide for this agent](lab-guide/SETUP-GUIDE.md)
- [Create an agent flow as a tool](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-flow-create)
- [Add tools to agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent)
- [Upload files as knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-file-upload)
- [Excel Online (Business) connector](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/)
