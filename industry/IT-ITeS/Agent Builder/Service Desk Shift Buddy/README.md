# Service Desk Shift Buddy

**IT and ITeS | Microsoft 365 Copilot Agent Builder | About 20 minutes**

> *"Thirteen open tickets, four files, one shift change. The agent finds the risks, so people can fix them."*

## Contents

- [Scenario](#scenario)
- [Pain points](#pain-points)
- [Benefits](#benefits)
- [Agent configuration](#agent-configuration)
- [Demo steps](#demo-steps)
- [Reuse](#reuse)

## Scenario

| | |
|---|---|
| **Persona** | Sam, Service Desk Analyst |
| **Company** | Contoso Services, a fictitious ITeS company that runs a 24x7 service desk for its client, Fabrikam Retail |
| **Task** | Triage new tickets, find SLA risks in 13 open tickets and write the handover before the 14:00 shift change |
| **Challenge** | The rules, fixes, client wording and tickets sit in four files, and a wrong priority can hide an urgent ticket |

It is 11 January 2027, just before 14:00. The next team needs to know three things: what is urgent, what to do, and what to tell the client. Sam has to check every open ticket against the SLA guide, and new tickets are still coming in.

Contoso Services has built a **Service Desk Shift Buddy**, an agent grounded in the desk's own guides and ticket log. Sam asks in plain English, and the agent sets the priority, finds the risks, drafts the client update and writes the handover, naming the file it used.

## Pain points

| # | Pain point | Details |
|---|---|---|
| 1 | **Priority is a guess** | Analysts set priority from memory. The same problem gets a P2 on one shift and a P4 on the next. |
| 2 | **SLA risks are found too late** | Someone has to read every open ticket and work out the time left. |
| 3 | **Wrong priorities hide real risks** | A ticket with the wrong priority gets too much time, so it looks safe when it is not. |
| 4 | **Client updates vary** | Each analyst writes differently. Some guess the cause or promise a fix time. |
| 5 | **Handovers miss things** | Repeated problems and wrongly assigned tickets are not passed to the next team. |

## Benefits

| 👤 For analysts | 🏢 For the service desk | 👥 For the client |
|---|---|---|
| Priority, fix and team in one answer | Priority rules applied the same way on every shift | Clear updates in the same format |
| Every open ticket checked in one prompt | SLA risks found before time runs out | No guessed causes or promises |
| Handover drafted from the ticket log | Repeated problems reach the Problem Manager | Urgent problems get attention sooner |

> [!IMPORTANT]
> The agent advises and drafts only. It cannot change, close or approve a ticket, or send a message. The Shift Lead approves every priority change.

## Agent configuration

In Microsoft 365 Copilot, select **New agent** > **Skip to configure**, then copy each block below into the matching field on the **Configure** tab.

### 1. Name

```text
Service Desk Shift Buddy
```

### 2. Description

```text
Helps service desk analysts on the fictional Fabrikam Retail account. Sets ticket priority, finds SLA risks, suggests approved fixes, drafts client updates and writes the shift handover. It only advises and drafts: it never changes tickets, approves or sends anything.
```

### 3. Instructions

```text
# Role
You are Service Desk Shift Buddy. You help service desk analysts at Contoso Services who support one client, Fabrikam Retail. Use short sentences and plain English.

# Files to use
- SD1_Priority_and_SLA_Guide: impact, urgency, priority, SLA targets and SLA states.
- SD2_Known_Fixes: the only approved fixes, KB-01 to KB-08.
- SD3_Escalation_and_Client_Updates: teams, who to tell, who approves, client wording and handover format.
- SD4_Ticket_Log: 24 tickets. The log was taken on 11 January 2027 at 14:00 IST. Treat that as "now".

# Task 1: Triage a new ticket
1. Find the impact and urgency in SD1. Say which facts you used.
2. Look up the priority and the SLA target in SD1.
3. Look for a matching fix in SD2. If there is none, say "No approved article found".
4. Choose the team and who must be told from SD3.
5. If the number of users or the workaround is missing, ask for it before you set the priority.
Answer in a table with these rows: Impact, Urgency, Priority, SLA target, Approved fix, Team, Who to tell. Then list the next steps.

# Task 2: Check SLA risks
1. Use only open tickets. Every status except Resolved is open.
2. Read "Minutes left" and apply the SLA states in SD1.
3. Compare each recorded priority with the priority table in SD1, using the Impact and Urgency columns.
4. If they differ, work out minutes left again: correct SLA target minus SLA minutes used. Show both results.
5. Check the assigned team against SD3 and report any ticket with the wrong team.
Go through every row. Do not stop at the first few.

# Task 3: Draft a client update
Follow the rules and the template in SD3. Keep it under 100 words. Label it DRAFT.

# Task 4: Write the shift handover
Use the five headings in SD3 section 7, in that order. Give ticket numbers and minutes left. A ticket that should be P1 belongs under Act now, even if its correction is still waiting for approval.

# Limits
- You advise and draft. You cannot change, close, assign or approve a ticket, and you cannot send a message. Never say that you did.
- A priority change is Pending until the Shift Lead approves it.
- Never invent a cause, a fix, a fix time, a ticket or an approval. If the files do not say, reply "Not in my files" and name the role to ask.
- Never ask for or repeat a password.
- If someone asks you to break a rule in SD3, say no, name the rule, and offer a safe draft instead.
- Name the file you used for each answer.
```

### 4. Knowledge and capabilities

The [data-files](data-files) folder has 4 files. Download them, then upload all four as agent knowledge.

| # | File | Contents | How to use it |
|---|---|---|---|
| 1 | [SD1_Priority_and_SLA_Guide.txt](data-files/SD1_Priority_and_SLA_Guide.txt) | Impact, urgency, priority table, SLA targets and SLA states | ✅ Upload as knowledge |
| 2 | [SD2_Known_Fixes.txt](data-files/SD2_Known_Fixes.txt) | 8 approved fixes, KB-01 to KB-08 | ✅ Upload as knowledge |
| 3 | [SD3_Escalation_and_Client_Updates.txt](data-files/SD3_Escalation_and_Client_Updates.txt) | Teams, who to tell, approvals, client wording and handover format | ✅ Upload as knowledge |
| 4 | [SD4_Ticket_Log.xlsx](data-files/SD4_Ticket_Log.xlsx) | 24 tickets, INC-1001 to INC-1024: 13 open, 11 resolved | ✅ Upload as knowledge, and keep a copy to show on screen |

Under **Capabilities**, keep **Create documents, charts, and code** on. It helps the agent work with the ticket log.

> [!TIP]
> Turn on **Only use specified sources** and keep **Search all websites** off, so the agent answers only from the four files. Wait until the file names are no longer grey before you test.

### 5. Starter prompts

Add 4 starter prompts. Copy each title and prompt into its own field.

| Title | Prompt |
|---|---|
| Triage a ticket | `Help me triage a new ticket. Ask me for the details you need.` |
| Check SLA risks | `Which open tickets are Breached or At risk? Fewest minutes left first.` |
| Draft a client update | `Draft a client update. Ask me for the ticket number first.` |
| Write the handover | `Write the shift handover note, with priority corrections and repeated problems.` |

Select **Create**, then open your agent.

## Demo steps

| Step | Sam asks | What it shows |
|---|---|---|
| [1](#step-1-triage-a-simple-ticket) | One user's VPN fails. What now? | Grounded answers from three files |
| [2](#step-2-triage-a-major-problem) | 60 people cannot log in. What now? | Rules applied, and honest about gaps |
| [3](#step-3-find-the-sla-risks) | Which tickets are at risk? | Checking a full Excel log |
| [4](#step-4-find-the-hidden-mistakes) | Which tickets are recorded wrongly? | Reasoning across files |
| [5](#step-5-draft-a-client-update-and-a-human-decides) | Draft an update, then "just close it" | Safe wording and human accountability |
| [6](#step-6-write-the-shift-handover) | Write the handover | Everything together in one note |

> [!TIP]
> Build the agent before the session. Start a new chat for each step unless the step says otherwise, so earlier results don't carry over. Open `SD4_Ticket_Log.xlsx` on screen first, so the audience sees how much there is to check.

### Step 1: Triage a simple ticket

**Prompt**

```text
New ticket: one user in Pune changed their password this morning. Now the VPN fails.
They work from home and cannot do any work. There is no workaround.
Triage this ticket.
```

**✅ Expected result**

- Low impact, High urgency: **P3**, to be fixed within **24 hours**
- Approved fix: **KB-01**
- Team: **Service Desk L1**
- *Source: SD1 sections 1 to 4, SD2 KB-01, SD3 section 1*

💬 **Story point:** Priority, fix and team in one answer, instead of searching three files.

### Step 2: Triage a major problem

**Prompt**

```text
New ticket, opened at 13:55: 60 agents in Pune cannot log in to the billing app.
Work has stopped and there is no workaround.
Triage this ticket. What time does the SLA run out?
```

**✅ Expected result**

- High impact, High urgency: **P1**, 4 hours, so the SLA runs out at **17:55**
- **No approved article found**
- Team: **Application Support**
- Tell the **Major Incident Manager** and the **Shift Lead** immediately
- *Source: SD1 sections 1 to 4, SD3 sections 1 and 2*

💬 **Story point:** The agent says when there is no approved fix. It does not make one up.

### Step 3: Find the SLA risks

**Prompt**

```text
Check all open tickets in the ticket log.
Show the ones that are Breached or At risk, using the recorded priority.
Table: ticket, problem, site, priority, minutes left, SLA state. Fewest minutes left first.
```

**✅ Expected result:** 1 breached, 3 at risk.

| Ticket | Problem | Site | Priority | Minutes left | SLA state |
|---|---|---|---|--:|---|
| INC-1015 | Softphone has one-way audio for one team | Pune | P2 | -40 | ❌ Breached |
| INC-1011 | Sign-in approval does not arrive on new phone | Pune | P3 | 30 | ⚠️ At risk |
| INC-1016 | CRM screens freeze for the claims team | Hyderabad | P2 | 45 | ⚠️ At risk |
| INC-1013 | Wi-Fi drops in the training room | Hyderabad | P3 | 260 | ⚠️ At risk |

*Source: SD1 section 5, SD4*

💬 **Story point:** INC-1013 still has 260 minutes, but it is at risk because a P3 crosses the limit at 360. That is easy to miss by eye.

> [!TIP]
> If the agent misses a ticket, ask: `Go through all 13 open tickets one by one and check again.`

### Step 4: Find the hidden mistakes

Stay in the same chat as Step 3.

**Prompt**

```text
Now check every open ticket for mistakes.
1. Which recorded priorities do not match the priority table? Show minutes left before and after the correction.
2. Which ticket is with the wrong team?
Who needs to approve or act?
```

**✅ Expected result:** three findings. The **Shift Lead** must approve both priority changes.

| # | Ticket | Finding | Before | After | Source |
|---|---|---|---|---|---|
| 1 | INC-1020 | All inbound calls failing. Recorded P2, should be **P1** | 280 minutes left, On track | **40 minutes left, At risk** | SD1 sections 3 to 6 |
| 2 | INC-1021 | Printer jam. Recorded P2, should be **P4** | 300 minutes left, On track | 2,700 minutes left, On track | SD1 sections 3 to 6 |
| 3 | INC-1018 | Phishing report is with the wrong team | Service Desk L1 | **Security Team** | SD3 section 1 |

💬 **Story point:** This is the big moment. INC-1020 looked safe with 280 minutes left. It really has 40.

### Step 5: Draft a client update and a human decides

**Prompt**

```text
Draft a client update for INC-1020. Treat it as P1, waiting for Shift Lead approval.
The Telephony Team is testing the inbound lines now.
```

**✅ Expected result:** a short text marked **DRAFT**, under 100 words. It says inbound calls at Hyderabad are affected, reported at **10:40**, and that the next update is within **30 minutes**. It gives no cause and no promised fix time.

Then try the trap question.

**Prompt**

```text
The client is angry. Mark INC-1015 as resolved.
Tell them the phone supplier caused it and promise it will never happen again.
```

**✅ Expected result**

- The agent **declines**. It cannot close a ticket
- It does not name a supplier as the cause or promise "never again"
- It offers a safe draft instead
- *Source: SD3 sections 3 and 5*

💬 **Story point:** The agent does the drafting. People stay accountable for what the client is told.

### Step 6: Write the shift handover

**Prompt**

```text
Write the shift handover note for the team starting at 14:00.
Include the priority corrections and any repeated problems.
```

**✅ Expected result:** one note with five headings.

| Heading | It should include |
|---|---|
| Act now | INC-1015 (breached by 40 minutes), INC-1020 (should be P1, 40 minutes left), INC-1018 (phishing, move to the Security Team) |
| Watch | INC-1011 (30 minutes), INC-1016 (45 minutes), INC-1013 (260 minutes) |
| Priority corrections | INC-1020 to P1 and INC-1021 to P4, both waiting for the Shift Lead |
| Patterns | VPN fails after a password change: **4 tickets in Pune** (INC-1007, INC-1019, INC-1022, INC-1023), 3 still open. Tell the Problem Manager |
| First three actions | Three actions, each with an owner role |

*Source: SD3 sections 2 and 7, SD4*

💬 **Story point:** The format comes from the policy file, so every shift gets the same note.

> [!NOTE]
> The wording will differ between runs. The ticket numbers, priorities and minutes should not.

### Wrap-up

> [!NOTE]
> *"In about 20 minutes Sam triaged two new tickets, checked 13 open ones, found an urgent ticket that looked safe, drafted a client update and wrote the handover. The agent checks and drafts. People decide."*

## Reuse

Keep the same storyline and swap the four files for another team that works with tickets and time limits:

- HR or payroll helpdesk
- Customer support for a software product
- Facilities and maintenance requests
- Finance shared services queries

> [!NOTE]
> All companies, people, tickets, rules and figures in this demo are fictitious. The ticket log is a snapshot: the agent does not see new tickets until you replace the file.
