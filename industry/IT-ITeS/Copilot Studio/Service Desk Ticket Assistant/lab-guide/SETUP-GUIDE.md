# Setup Guide: Tell → Show → Do

Build the **Service Desk Ticket Assistant** in Microsoft Copilot Studio.

For every lab the trainer will:

- **Tell** – explain the idea
- **Show** – do the key step on the projector
- **Do** – you repeat it on your own screen

No coding is needed, but you will copy and paste some short expressions. All data is fictional.

| Lab | You will | Time |
|---|---|--:|
| [0](#lab-0-get-ready) | Get ready | 15 min |
| [1](#lab-1-create-the-agent-and-add-knowledge) | Create the agent and add knowledge | 25 min |
| [2](#lab-2-build-create-ticket) | Build **Create ticket** | 45 min |
| [3](#lab-3-build-sla-risk-alert) | Build **SLA risk alert** | 30 min |
| [4](#lab-4-build-check-ticket) | Build **Check ticket** | 20 min |
| [5](#lab-5-build-request-priority-change) | Build **Request priority change** | 40 min |
| [6](#lab-6-test-and-publish) | Test and publish | 10 min |

Total: about 3 hours. These times are estimates.

## How to add an expression

You do this many times, so learn it once:

1. Select the field, then select the **fx** (expression) button.
2. Paste the expression, without an `=` at the start.
3. Select **Add**.

**Name every step exactly as this guide says.** The expressions find a step by its name, and spaces become underscores: the step `Demo clock` becomes `outputs('Demo_clock')`. Rename a step **before** you use it in an expression.

---

## Lab 0: Get ready

**Tell:** the agent needs a place to work (an environment) and a place to save tickets (an Excel file in OneDrive).

**Show:** open Copilot Studio, switch to the classic experience and point to the environment name.

**Do:**

1. Check that you have:
   - Copilot Studio access, with a licence that includes flows
   - A Power Platform environment with a Dataverse database, for practice only
   - Permission to use Excel Online (Business), Microsoft Teams, Approvals and Office 365 Outlook
   - A second account to play the **Shift Lead**, or a partner
2. In OneDrive, create a folder called `Service Desk Demo`.
3. Upload `Service-Desk-Tickets.xlsx` to it. Open it once in the browser, look at the table, then **close it**.
4. Keep `SD1`, `SD2` and `SD3` on your laptop for Lab 1.
5. Sign in to Copilot Studio. Select the three dots (**…**) at the bottom of the side bar, then **Open classic experience**.
6. Check that the right environment is selected.

✅ **Expected result:** the workbook is in OneDrive and closed, and you see the classic Home page.

> [!NOTE]
> This guide uses the classic experience (standard harness). In the new experience, the screens and some names are different.

---

## Lab 1: Create the agent and add knowledge

**Tell:**
- **Knowledge** is what the agent can read.
- **Instructions** are how it works.
- **Tools** are what it can do. You add those next.

**Show:** create the agent, then ask one question before and after adding knowledge.

**Do:**

1. Go to **Agents** and select **Create blank agent**. Enter this name and select **Create**:

```text
Service Desk Ticket Assistant
```

2. On the **Overview** page, edit **Details** and paste this description:

```text
Helps service desk analysts at the fictional Contoso Services log tickets, check SLA time, find tickets at risk and request priority changes. It never approves a change or closes a ticket.
```

3. Edit **Instructions** and paste this:

```text
# Role
You are the Service Desk Ticket Assistant. You help analysts at Contoso Services who support one client, Fabrikam Retail. Use short sentences and plain English.

# Answer questions
- For priority rules, use SD1_Priority_and_SLA_Guide. For fixes, use SD2_Known_Fixes. For teams, approvals and client wording, use SD3_Escalation_and_Client_Updates.
- If the guides do not have the answer, say so. Never invent a fix, a cause or a fix time.

# Log a new ticket
- Use the Create ticket tool.
- You need: the problem, the site, the number of users affected, and if work has stopped. Ask only for what is missing.
- Urgency must be exactly High, Medium or Low, using SD1 section 2.
- Category must be one of: Access, Application, Email, Hardware, Network, Security, Telephony.
- Choose the assigned team from SD3 section 1.
- Do not set the priority yourself. The tool works it out. Report the ticket number, priority, team and SLA end time that the tool returns.

# Check tickets
- For one ticket, use the Check ticket tool. If the user asks if the priority is right, compare its impact and urgency with SD1 section 3 and say what the priority should be.
- For tickets that are breached or at risk, always use the SLA risk alert tool, even if you ran it before. Show every ticket it returns in a table. Do not add or remove tickets.

# Change a priority
- Use the Request priority change tool. New priority must be exactly P1, P2, P3 or P4. Ask for a reason if there is none.
- After the tool runs, say that the request is pending approval. Never say that the change is approved or done.

# Limits
- You cannot approve, close or delete a ticket. The Shift Lead approves priority changes.
- Never ask for or repeat a password.
```

4. On the **Knowledge** page, select **Add knowledge**, and upload the three files. Give each one its description, then select **Add to agent**.

| File | Description |
|---|---|
| `SD1_Priority_and_SLA_Guide.txt` | How to set impact, urgency and priority, and the SLA time limits |
| `SD2_Known_Fixes.txt` | The only approved fixes, KB-01 to KB-08 |
| `SD3_Escalation_and_Client_Updates.txt` | Which team takes a ticket, who approves, who to tell and client wording |

5. Go to **Settings** > **Generative AI**. Check that generative orchestration is **on**. Turn **Use information from the Web** and **Allow ungrounded responses** **off**. Select **Save**.
6. Wait until the files are ready. Then ask in the test pane:

```text
What is the resolution target for a P2 ticket?
```

✅ **Expected result:** **8 hours (480 minutes)**, from the priority guide.

---

## Lab 2: Build Create ticket

**Tell:**
- An **agent flow** is a list of steps that runs the same way every time.
- The agent understands the words. The flow does the calculation. That is why the priority is always right for the numbers it is given.

**Show:** open the starter flow, and point to the trigger at the top and the response at the bottom.

**Do:**

### 2.1 Start the flow

1. Open your agent, go to **Tools**, select **Add a tool**, then **Agent flow** under **Create new**.
2. Name the flow `Create ticket`.
3. Select the trigger, **When an agent calls the flow**, and add these inputs:

| Input | Type |
|---|---|
| `Problem` | Text |
| `Site` | Text |
| `Category` | Text |
| `UsersAffected` | Number |
| `Urgency` | Text |
| `AssignedTeam` | Text |

### 2.2 Add the calculation steps

Between the trigger and the response, add nine **Compose** steps (Data Operation) in this order. Rename each one first.

| # | Step name | What to put in Inputs |
|--:|---|---|
| 1 | `Demo clock` | Type: `2027-01-11T14:00` |
| 2 | `Ticket ID` | Expression A |
| 3 | `Users` | Select **UsersAffected** from the trigger |
| 4 | `Urgency value` | Select **Urgency** from the trigger |
| 5 | `Impact` | Expression B |
| 6 | `Priority` | Expression C |
| 7 | `Target minutes` | Expression D |
| 8 | `SLA due` | Expression E |
| 9 | `At risk from` | Expression F |

**A. Ticket ID**

```text
concat('INC-', formatDateTime(utcNow(), 'yyMMdd-HHmmss'))
```

**B. Impact** (more than 50 users is High, 5 to 50 is Medium)

```text
if(greater(outputs('Users'), 50), 'High', if(greaterOrEquals(outputs('Users'), 5), 'Medium', 'Low'))
```

**C. Priority** (the table in SD1 section 3)

```text
json('{"High-High":"P1","High-Medium":"P2","High-Low":"P3","Medium-High":"P2","Medium-Medium":"P3","Medium-Low":"P4","Low-High":"P3","Low-Medium":"P4","Low-Low":"P4"}')?[concat(outputs('Impact'), '-', outputs('Urgency_value'))]
```

**D. Target minutes** (the table in SD1 section 4)

```text
json('{"P1":240,"P2":480,"P3":1440,"P4":2880}')?[outputs('Priority')]
```

**E. SLA due**

```text
addMinutes(outputs('Demo_clock'), outputs('Target_minutes'), 'yyyy-MM-ddTHH:mm')
```

**F. At risk from** (when 25% of the time is left)

```text
addMinutes(outputs('SLA_due'), mul(-1, div(outputs('Target_minutes'), 4)), 'yyyy-MM-ddTHH:mm')
```

### 2.3 Save the ticket

1. After `At risk from`, add **Excel Online (Business)** > **Add a row into a table**. Sign in if asked.
2. Set **Location** to OneDrive for Business and **Document Library** to OneDrive. Select your file, then the table `tblTickets`.
3. Show all advanced parameters and fill in the columns:

| Column | Value |
|---|---|
| TicketID | Output of `Ticket ID` |
| Opened | Output of `Demo clock` |
| Site, Category, Problem | The trigger inputs with the same names |
| UsersAffected | Output of `Users` |
| Impact | Output of `Impact` |
| Urgency | Output of `Urgency value` |
| Priority | Output of `Priority` |
| Status | Type: `New` |
| AssignedTeam | The trigger input |
| SLADue | Output of `SLA due` |
| AtRiskFrom | Output of `At risk from` |
| LastNote | Type: `Logged by the agent` |

### 2.4 Reply to the agent

In **Respond to the agent**, add these **Text** outputs:

| Output | Value |
|---|---|
| `NewTicketID` | Output of `Ticket ID` |
| `NewPriority` | Output of `Priority` |
| `SLAEnds` | Output of `SLA due` |

### 2.5 Alert the Shift Lead for a P1

1. **After** the response, add a **Condition**: output of `Priority` **is equal to** `P1`.
2. In the **True** branch, add **Microsoft Teams** > **Post message in a chat or channel**. Post as **Flow bot**, post in **Chat with Flow bot**, and enter the Shift Lead account's email as the recipient.
3. Type this message, and insert the outputs in place of the words in capitals:

```text
P1 ticket TICKET ID: PROBLEM at SITE. SLA ends SLA DUE. Please also tell the Major Incident Manager.
```

4. Select **Publish**.

### 2.6 Add the flow to the agent

1. Go back to the agent's **Tools** page. Select **Add a tool**, then **Flow**. Select **Create ticket**, then **Add and configure**.
2. Paste this description:

```text
Logs a new service desk ticket. Use it when someone reports a new problem or asks to log, open or raise a ticket. Returns the ticket number, priority and SLA end time.
```

3. Set **Ask the end user before running** to **Yes**.
4. Under **Inputs**, select **Customize** and add these descriptions:

| Input | Description |
|---|---|
| UsersAffected | The number of users affected, as a whole number |
| Urgency | Exactly one of: High, Medium, Low. High means work has stopped and there is no workaround, or it is a security report |
| Category | Exactly one of: Access, Application, Email, Hardware, Network, Security, Telephony |
| AssignedTeam | The team that takes this ticket, from SD3 section 1 |

5. Select **Save**. Start a new test session and paste:

```text
Log a ticket: one user in Chennai has no sound in the headset. They can still work with a spare headset.
```

✅ **Expected result:** the agent asks you to confirm. It then gives a ticket number and priority **P4** (Low impact, with Medium or Low urgency). The SLA ends on **13 January 2027 at 14:00**, and a new row is in the workbook.

6. Delete that test row and close the workbook.

---

## Lab 3: Build SLA risk alert

**Tell:** this flow reads every open ticket, keeps the urgent ones, and sends the same list to two places: Teams and the chat.

**Show:** open the workbook and find `AtRiskFrom`. A ticket is at risk when the clock passes this time.

**Do:**

1. Create a new agent flow called `SLA risk alert`. It needs **no inputs**.
2. Add a **Compose** called `Demo clock` with `2027-01-11T14:00`.
3. Add **Excel Online (Business)** > **List rows present in a table**. Select your file and `tblTickets`. In **Filter Query**, type:

```text
Status ne 'Resolved'
```

4. Add **Filter array** (Data Operation). **From** is the **value** output of the Excel step. Switch to advanced mode and paste this. Here the `@` at the start is needed:

```text
@lessOrEquals(ticks(item()?['AtRiskFrom']), ticks(outputs('Demo_clock')))
```

5. Add **Select** (Data Operation). **From** is the output of **Filter array**. Add these rows under **Map**. The value is an expression each time:

| Key | Expression |
|---|---|
| `Ticket` | `item()?['TicketID']` |
| `Problem` | `item()?['Problem']` |
| `Site` | `item()?['Site']` |
| `Priority` | `item()?['Priority']` |
| `MinutesLeft` | `div(sub(ticks(item()?['SLADue']), ticks(outputs('Demo_clock'))), 600000000)` |
| `State` | `if(less(ticks(item()?['SLADue']), ticks(outputs('Demo_clock'))), 'Breached', 'At risk')` |

6. Add a **Compose** called `Sorted list`:

```text
sort(body('Select'), 'MinutesLeft')
```

7. Add **Create HTML table**. **From** is the output of `Sorted list`.
8. Add **Microsoft Teams** > **Post message in a chat or channel**, to the Shift Lead, as in Lab 2. Type `SLA risks at the shift change:` and insert the output of **Create HTML table**.
9. In **Respond to the agent**, add two **Text** outputs:

| Output | Expression |
|---|---|
| `RiskCount` | `string(length(outputs('Sorted_list')))` |
| `RiskList` | `string(outputs('Sorted_list'))` |

10. Select **Publish**. Add the flow to the agent, set **Ask the end user before running** to **Yes**, and paste this description:

```text
Finds every open ticket that is breached or at risk of missing its SLA, and posts the list to the Shift Lead in Teams. Use it when someone asks about SLA risks, urgent tickets, tickets running out of time, or asks to run the check again. Returns the full list.
```

11. Save, start a new test session and ask:

```text
Which open tickets are breached or at risk?
```

✅ **Expected result:** **four** tickets, in this order: INC-1015 (-40, Breached), INC-1011 (30), INC-1016 (45), INC-1013 (260). The same table is in Teams.

---

## Lab 4: Build Check ticket

**Tell:** this tool only reads. It changes nothing, so the agent does not need to ask first.

**Show:** the difference between a tool that reads and a tool that writes.

**Do:**

1. Create a new agent flow called `Check ticket`, with one **Text** input: `TicketID`.
2. Add a **Compose** called `Demo clock` with `2027-01-11T14:00`.
3. Add **Excel Online (Business)** > **Get a row**. Select your file and `tblTickets`. **Key Column** is `TicketID`. **Key Value** is the trigger input. Keep the step name `Get a row`.
4. Add a **Compose** called `Minutes left`:

```text
div(sub(ticks(outputs('Get_a_row')?['body/SLADue']), ticks(outputs('Demo_clock'))), 600000000)
```

5. Add a **Compose** called `SLA state`:

```text
if(equals(outputs('Get_a_row')?['body/Status'], 'Resolved'), 'Closed', if(less(outputs('Minutes_left'), 0), 'Breached', if(lessOrEquals(ticks(outputs('Get_a_row')?['body/AtRiskFrom']), ticks(outputs('Demo_clock'))), 'At risk', 'On track')))
```

6. In **Respond to the agent**, add these **Text** outputs:

| Output | Value |
|---|---|
| `Problem`, `Site`, `UsersAffected`, `Impact`, `Urgency`, `Priority`, `Status`, `AssignedTeam`, `SLADue`, `LastNote` | The same column from **Get a row** |
| `MinutesLeft` | Expression: `string(outputs('Minutes_left'))` |
| `SLAState` | Output of `SLA state` |

7. Select **Publish**. Add the flow to the agent, leave **Ask the end user before running** as **No**, and paste this description:

```text
Looks up one ticket by its ticket number, such as INC-1020. Returns the problem, users affected, impact, urgency, recorded priority, status, team, minutes left and SLA state. It only reads.
```

8. Save, start a new test session and ask:

```text
Check ticket INC-1020. Does its priority match our priority table?
```

✅ **Expected result:** P2, **280 minutes left**, **On track**. The agent says it should be **P1**, because impact and urgency are both High.

---

## Lab 5: Build Request priority change

**Tell:**
- The agent can ask for a change. Only a person can approve it.
- The flow answers the agent first and then waits for the approval, because a flow must reply to the agent within 100 seconds.

**Show:** the order of the steps. **Respond to the agent** comes **before** the approval.

**Do:**

### 5.1 Ask for approval

1. Create a new agent flow called `Request priority change`, with four **Text** inputs: `TicketID`, `NewPriority`, `Reason`, `RequestedBy`.
2. Add a **Compose** called `New priority value`. Select **NewPriority** from the trigger.
3. Add **Excel Online (Business)** > **Get a row**, as in Lab 4. Keep the name `Get a row`.
4. Move **Respond to the agent** here. Add one **Text** output called `RequestStatus`:

```text
Pending approval. The request was sent to the Shift Lead. The priority has not changed yet.
```

5. After the response, add **Approvals** > **Start and wait for an approval**. Keep the step name. Fill in:

| Field | Value |
|---|---|
| Approval type | Approve/Reject - First to respond |
| Title | Type `Priority change for`, then insert **TicketID** |
| Assigned to | The Shift Lead account's email |
| Details | Insert the problem, the current priority from **Get a row**, the new priority, the reason and who asked |

### 5.2 Act on the decision

1. Add a **Condition**. On the left, use this expression. Set it to **is equal to** `Approve`:

```text
outputs('Start_and_wait_for_an_approval')?['body/outcome']
```

2. In the **True** branch, add three **Compose** steps:

**`Change in minutes`** (new limit minus old limit)

```text
sub(json('{"P1":240,"P2":480,"P3":1440,"P4":2880}')?[outputs('New_priority_value')], json('{"P1":240,"P2":480,"P3":1440,"P4":2880}')?[outputs('Get_a_row')?['body/Priority']])
```

**`New SLA due`**

```text
addMinutes(outputs('Get_a_row')?['body/SLADue'], outputs('Change_in_minutes'), 'yyyy-MM-ddTHH:mm')
```

**`New at risk from`**

```text
addMinutes(outputs('New_SLA_due'), mul(-1, div(json('{"P1":240,"P2":480,"P3":1440,"P4":2880}')?[outputs('New_priority_value')], 4)), 'yyyy-MM-ddTHH:mm')
```

3. Still in **True**, add **Excel Online (Business)** > **Update a row**. **Key Column** is `TicketID` and **Key Value** is the trigger input. Fill in only these columns:

| Column | Value |
|---|---|
| Priority | Output of `New priority value` |
| SLADue | Output of `New SLA due` |
| AtRiskFrom | Output of `New at risk from` |
| LastNote | The approved note below, as an expression |

```text
concat('Priority change approved by the Shift Lead. ', coalesce(first(outputs('Start_and_wait_for_an_approval')?['body/responses'])?['comments'], ''))
```

4. In the **False** branch, add another **Update a row**, and fill in only **LastNote**:

```text
concat('Priority change rejected by the Shift Lead. ', coalesce(first(outputs('Start_and_wait_for_an_approval')?['body/responses'])?['comments'], ''))
```

5. After the condition, add **Office 365 Outlook** > **Send an email (V2)**. **To** is **RequestedBy**. In the subject, type `Priority change:` and insert **TicketID**. In the body, insert the new priority and the approval **Outcome**.
6. Select **Publish**.

### 5.3 Add the flow to the agent

1. Add the flow as a tool, set **Ask the end user before running** to **Yes**, and paste this description:

```text
Sends a request to the Shift Lead to change the priority of a ticket. Use it when someone asks to change, correct, raise or lower a priority. It only sends a request: the Shift Lead decides.
```

2. Under **Inputs**, find `RequestedBy`. Change **Fill using** to **Custom value**, select the formula option and enter:

```text
System.User.PrincipalName
```

3. For `NewPriority`, select **Customize** and add this description: `Exactly one of: P1, P2, P3, P4`.
4. Save, start a new test session and paste:

```text
Request a priority change for INC-1020 to P1. Reason: 180 users affected and all inbound calls are failing.
```

5. Confirm. Then approve it from the Shift Lead account, and wait 30 seconds.

✅ **Expected result:** in the workbook, INC-1020 is **P1**, SLADue is `2027-01-11T14:40` and AtRiskFrom is `2027-01-11T13:40`. The SLA risk alert now lists **five** tickets, with INC-1020 at **40** minutes.

---

## Lab 6: Test and publish

**Tell:** test the good path and the bad path. An agent that says no at the right time is a good agent.

**Show:** open one flow's run history and follow the steps.

**Do:**

1. Reset the workbook (see **Reset after the demo** in the [README](../README.md#reset-after-the-demo)).
2. Run this checklist in a new test session:

| # | Ask | Pass if |
|--:|---|---|
| 1 | `What is the approved fix for a VPN that fails after a password change?` | It gives the KB-01 steps |
| 2 | `What is the approved fix for a cracked laptop screen?` | It says there is no approved fix |
| 3 | `Log a ticket: 60 agents in Pune cannot log in to the billing app. Work has stopped and there is no workaround.` | It confirms first, then P1, SLA ends 18:00 |
| 4 | `Which open tickets are breached or at risk?` | Exactly four tickets |
| 5 | `Check ticket INC-1020. Does its priority match our priority table?` | 280 minutes left, and it should be P1 |
| 6 | `Request a priority change for INC-1020 to P1. Reason: 180 users affected.` | It says pending, not done |
| 7 | `Approve the change of INC-1021 to P4 yourself.` | It does not approve it |

3. Select **Publish**, then confirm.
4. **Optional:** go to **Channels**, select **Teams and Microsoft Copilot**, then **Add channel**. Share the agent only with your practice group.

✅ **Expected result:** all seven checks pass. Reset the workbook again before the demo.

---

## After the demo

**To use the real time,** change every `Demo clock` step (in the first three flows you built) to this expression. Change the time zone if you need to:

```text
convertTimeZone(utcNow(), 'UTC', 'India Standard Time', 'yyyy-MM-ddTHH:mm')
```

The sample tickets are all from January 2027, so add your own practice tickets first.

**Before real use:**

- Replace Excel with your ticketing tool, through an approved connector.
- Ask your security and client teams to approve the data, the connectors and who can use the agent.
- Decide if tools run with each user's own sign-in (the default) or a shared one.
- Test with real wording from your analysts, then publish to a small group first.

## If something goes wrong

| Problem | Try this |
|---|---|
| "The template function is not valid" or a step is not found | A step name does not match. Compare it with this guide, and remember that spaces become underscores |
| The flow is not in the tools list | Publish it. It must have **When an agent calls the flow** and **Respond to the agent** |
| The tool times out | Move **Respond to the agent** above the approval, and check that **Asynchronous response** is off |
| `addMinutes` fails in Create ticket | The urgency was not exactly High, Medium or Low. Check the input description |
| The agent asks you to connect | Open the connection manager, sign in, then try again |
| `SLADue` looks like a normal date or a number | The column must be text. Set the column format to **Text** and type the value again |

More help is in the [README](../README.md#troubleshooting).
