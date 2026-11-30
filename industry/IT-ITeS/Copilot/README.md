# From Request to Approved Tool: Software Request Assistant (Copilot Studio)

<!-- Add a banner or architecture image here, for example: ![Software Request Assistant](images/software-request-assistant.png) -->

**Fabrikam InfoTech Services**, a fictional IT services company, is starting a new client project for Tailspin Bank. Priya is a Delivery Lead. She needs a load-testing tool for 25 testers, costing about **$18,000 a year**. Priya doesn't buy software often. She isn't sure which approval path applies, whether Information Security must review the tool, or who signs off. Once she emails the request, she can't see where it is. At the same time, **four software licences and certificates end within 60 days**, including the SSL certificate for a client portal, and nobody has started the renewals.

This demo shows one agent built in Microsoft Copilot Studio and delivered as one solution. The agent:

- answers questions from the Fabrikam Software and SaaS Policy
- collects a software request in an adaptive card
- works out the approval path and approver from the annual cost
- logs the request in Excel and sends it to a person for approval
- reports the request's status when asked
- flags licences and certificates that are about to expire, in Teams and Outlook

| Agent | Who uses it | What it does |
|---|---|---|
| **Software Request Assistant** | Delivery and project staff who request software, SaaS tools or certificates, and the approvers who decide on the requests | Answers software policy questions with section citations, raises a software request, routes it to the right approver by annual cost, logs it with a Request ID, tracks its status and reminds owners about licences and certificates ending within 60 days. **It never approves anything itself.** |

| Step | What the employee asks | What the agent gives back |
|---|---|---|
| 1. Answer | *Which approval path do I need, and who approves it?* | A short answer from the policy, with the section number |
| 2. Act | *I need to request a software tool* | An adaptive card, then a summary with the approval path and approver. The request goes for approval after the employee confirms |
| 3. Track | *What's the status of my request?* | The status, approver, approver comments and last update from the request log |
| 4. Remind | *Which licences are expiring soon?* | A table of active licences and certificates ending within 60 days, posted in Teams and sent by email, with the policy's 60-day rule applied |

> [!NOTE]
> **Agent Builder version:** You can start the same story as an Agent Builder demo, where an agent only advises Priya on the rules: *Software Policy Coach (Agent Builder)*. [Add the link if you publish that version.] This Copilot Studio version takes action: it raises the request, routes it, logs it and sends reminders.

> [!TIP]
> **Rebuild it step by step:** This README covers importing the finished solution and running the demo. To build the solution yourself, follow the Word guide **Setup Guide - Software Request Assistant.docx** in the `lab-guide` folder (Labs 0 to 3, about 3.5 hours).

> [!IMPORTANT]
> All companies, clients, vendors, tools, people, licence numbers and figures in this demo are fictional. Never enter real client names, vendor contracts, staff names or licence keys.

## Pain points and demonstrated benefits

| Pain point | How the agent helps | Business benefits |
|---|---|---|
| Employees who rarely buy software choose the wrong approval path, so requests go to the wrong approver or skip the security review | Works out the approval path and approver from the annual cost, using the thresholds in the policy | The right approver every time, and no tools bought without a security review |
| IT Procurement answers the same "can I buy this tool?" questions every day | Answers only from the approved policy, cites the section and says so when the answer isn't there | Consistent answers that can be checked, and less work for IT Procurement |
| Requests arrive in emails and chats with missing users, costs or reasons | Collects every required field in one adaptive card and shows a summary to confirm before anything is sent | Complete requests on the first try |
| Approvals get lost in inboxes, and nobody knows whether a request is waiting, approved or rejected | Logs each request in Excel with a Request ID, sends it through the Approvals app, records the decision and comment, and emails the outcome to the requester | One record of every request and decision, and status on demand |
| Teams buy tools the company already has (shadow IT and duplicate licences) | The approver sees the request in one place, and the log records rejections such as duplicate tools | Lower licence costs and fewer unmanaged tools |
| SSL certificates and SaaS subscriptions expire without warning, causing client outages, SLA penalties or rushed renewals | Lists active licences and certificates ending within 60 days, posts them in Teams and by email, and applies the policy's 60-day rule | No service outages caused by expired licences or certificates, and renewals planned on time |

## Files in this folder

| File | Contents | Used for |
|---|---|---|
| `solution/SoftwareRequestAssistant_1_0_0_0.zip` | Unmanaged solution **Software Request Assistant**, version 1.0.0.0, publisher *IT and ITeS* (prefix `ites`). It holds the agent with its knowledge and topics, 3 agent flows and 4 connection references. [Add the exported .zip here. Update the file name if your version differs.] | Importing the demo into your environment |
| `data-files/Fabrikam Software and SaaS Policy.docx` | The fictional Fabrikam rules: cost thresholds, approval paths, approvers, duplicate tools, request splitting, Information Security review, client data, exceptions and renewals (section 9) | The agent's knowledge source |
| `data-files/Software Requests.xlsx` | Request log, table `tblRequests`, with 3 sample requests: **SR-0001** (Approved), **SR-0002** (Pending approval) and **SR-0003** (Rejected as a duplicate tool) | Logging and looking up requests (Lab 2) |
| `data-files/Licence Register.xlsx` | Licence and certificate register, table `tblLicences`, with 8 items, **LC-2401 to LC-2408**. End dates are formulas based on today's date, so the reminder results are the same whenever you run the demo | Licence and certificate expiry reminders (Lab 3) |
| `lab-guide/Setup Guide - Software Request Assistant.docx` | Step-by-step Word guide that builds the agent in Labs 0 to 3 and exports it as a solution. It includes every value to copy and paste, every test prompt and every expected result | Building the solution yourself |

## Configuration

Everything in this section comes with the solution, so you don't need to build anything.

### Agent

| Setting | Value |
|---|---|
| Name | Software Request Assistant |
| Description | Helps Fabrikam InfoTech employees request software, SaaS tools and certificates, route requests to the right approver, track their status and stay ahead of expiring licences and certificates. |
| Orchestration | **Generative orchestration on** (Settings > Generative AI). The agent needs it to call the tools from chat. |
| Knowledge settings | **Web search and general knowledge off**, so answers come only from the policy |
| Instructions | Answer only from the Fabrikam Software and SaaS Policy and cite the section number. Keep answers short. Use the *Raise a software request* topic for new requests, the *Check request status* tool for Request IDs and the *Licence expiry reminder* tool for expiring licences or certificates. Never approve requests, because the approver decides. |

### Knowledge, topics and tools

| Component | Type | Purpose |
|---|---|---|
| Fabrikam Software and SaaS Policy | Knowledge (Word file) | The software buying rules. The agent cites sections such as **4** (approval paths and approvers), **3.2** (no duplicate tools), **3.3** (no splitting requests), **5** (client data and security review), **7** (exceptions) and **9.1** (the 60-day renewal rule). |
| Approval path by cost | Topic | Asks for the estimated annual cost and returns the approval path and approver from fixed conditions |
| Raise a software request | Topic | Collects the request in an adaptive card and works out `ApprovalPath`, `Approver` and `ApproverEmail` with Power Fx. It shows a summary card and asks the employee to confirm before it calls the submission flow |
| Submit software request | Tool (agent flow): adds and changes data, sends email | Creates a Request ID (`SR-yyMMdd-HHmmss`), adds a row to `tblRequests` with status *Pending approval* and responds to the agent straight away. It then starts an approval, updates the row to *Approved* or *Rejected* with the approver's comment and emails the outcome to the requester. |
| Check request status | Tool (agent flow), read-only | Gets a request by Request ID and returns its `Status`, `Approver`, `ApproverComments` and `LastUpdated` |
| Licence expiry reminder | Tool (agent flow): sends a Teams message and an email | Lists active items in `tblLicences` that end within 60 days and posts them as a table in Teams (Flow bot chat). It emails the same table and returns it to the agent |

> [!IMPORTANT]
> **Human in control:** The agent shows a summary card and asks **"Submit this request to the approver?"** before it sends anything. The approver decides in the Approvals app. The agent never approves or rejects a request.

### Cost thresholds used for routing

| Estimated annual cost | Approval path | Approver |
|---|---|---|
| Up to $1,000 | **Catalogue purchase** (tool from the approved software catalogue, no quote needed) | Project Manager |
| Up to $10,000 | **Team purchase** (at least 1 vendor quote and the security checklist) | Delivery Head |
| Up to $50,000 | **Department purchase** (at least 3 vendor quotes and an Information Security review) | IT Director |
| Above $50,000 | **Enterprise purchase** (at least 3 vendor quotes, an Information Security review and an architecture review) | Technology Steering Committee |

The *Raise a software request* topic sets the approval path with this Power Fx formula. `Approver` and `ApproverEmail` follow the same pattern:

```
If(
    Topic.AnnualCost <= 1000, "Catalogue purchase",
    Topic.AnnualCost <= 10000, "Team purchase",
    Topic.AnnualCost <= 50000, "Department purchase",
    "Enterprise purchase"
)
```

### Connection references

| Connector | Used by |
|---|---|
| Office 365 Outlook | The outcome email to the requester and the licence reminder email |
| Excel Online (Business) | The request log and the licence register |
| Approvals | The approval sent to the approver |
| Microsoft Teams | The licence reminder in the Flow bot chat |

All four are standard connectors.

## Set up the demo

> [!IMPORTANT]
> Use **two accounts** for the role-play. One **requester** account (Priya) chats with the agent, raises the request and receives the outcome email. One **approver** account reviews and approves the request. The same approver account plays every approver; the title shown still follows the cost. Use separate browser profiles or devices so the sign-ins don't mix.

**Requirements:** A demo tenant with a Power Platform environment that has a Dataverse database (needed for solutions and the Approvals connector), Copilot Studio access, and the four connectors allowed by the environment's data policy. The flows send real email and Teams messages from the account used for the connections. To import a solution, you need the System Administrator or System Customizer security role.

1. **Prepare the Excel files.** Copy `Software Requests.xlsx` and `Licence Register.xlsx` from `data-files` to the requester account's OneDrive, for example to a folder named **Fabrikam Demo**. Open `Licence Register.xlsx` and replace every `OwnerEmail` value with your work email. Then close both files: an open file can cause lock errors when the flows write to it.
2. **Import the solution.** In Power Apps or Copilot Studio, open **Solutions** in your demo environment, select **Import solution** and choose `solution/SoftwareRequestAssistant_1_0_0_0.zip`.
3. **Set up the connections.** Create or select a connection for each connection reference: Office 365 Outlook, Excel Online (Business), Approvals and Microsoft Teams.
4. **Publish.** When the import finishes, select **Publish all customizations**.
5. **Point the flows at your Excel files.** Each flow points to a specific file. Open each Excel step in *Submit software request*, *Check request status* and *Licence expiry reminder*, and select your copy of the file and its table (`tblRequests` or `tblLicences`).
6. **Set the approver.** In the *Raise a software request* topic, open the `ApproverEmail` formula and replace all four example addresses with the approver account's email. Paste the real address without square brackets. Keep the flow input `RequestedBy` mapped to `System.User.PrincipalName`, so the outcome email goes to the requester.
7. **Set the reminder recipient.** In *Licence expiry reminder*, set the Teams **Recipient** and the email **To** to the mailbox that should receive the reminders, usually your own.
8. **Check the knowledge and flows.** Under **Knowledge**, check that *Fabrikam Software and SaaS Policy* shows **Ready**. If it's missing, upload `data-files/Fabrikam Software and SaaS Policy.docx` again. Turn on the three flows if they're off, then **Publish** the agent.
9. **Test the agent.** Signed in as the requester account, open the agent's **Test** pane and ask *What is the status of SR-0003?* The answer should show **Rejected**, with a comment about using the existing enterprise tool.
10. **Publish to Teams and Microsoft 365 Copilot (optional).** The demo runs in the Test pane, so you don't need a channel. To also show the agent in Teams, go to **Channels** and add **Teams and Microsoft 365 Copilot**.

For click-by-click steps, see *Before you start*, *Lab 2* and *When someone imports the solution* in **Setup Guide - Software Request Assistant.docx**.

> [!TIP]
> **Teaching a class?** Each participant must use their own copy of both workbooks. If many people write to one file at the same time, they get lock errors.

## Demo journey

| Stage | Time | Story |
|---|---|---|
| 1. Set the scene | 1 min | Priya needs an $18,000-a-year load-testing tool for a client project and doesn't know the rules. Four licences and certificates are also about to expire. |
| 2. Ask a rule | 2 min | The agent answers from the policy, cites the section and says so when the answer isn't there. |
| 3. Raise a software request | 3 min | One card collects the request. The agent works out *Department purchase* and the *IT Director* from the cost, and sends the request after Priya confirms. |
| 4. The approver decides | 2 min | The approver approves in the Approvals app. The log updates and Priya gets the outcome by email. |
| 5. Check status | 2 min | Priya asks for the status by Request ID. SR-0003 shows a duplicate tool request that the approver caught. |
| 6. Catch expiring licences | 3 min | The agent lists four items ending within 60 days, including a client portal SSL certificate. It posts them in Teams and by email, and applies the 60-day rule. |
| 7. Wrap-up | 1 min | One agent that answers, acts, tracks and reminds. People still decide. |

The full story takes about **14 minutes**. Run it in the agent's **Test** pane, so the audience can see each topic and tool in the activity map. Each stage asks a separate question, so you can show fewer stages if you're short of time. Before each session, check that the data is in its original state (see [Reset after the demo](#reset-after-the-demo)).

### Stage 1 - Set the scene

Show the agent's **Overview**: one knowledge file, two topics and three agent flows. Explain that all data is fictional and that Priya is a Delivery Lead at Fabrikam InfoTech Services. Open `Software Requests.xlsx` and `Licence Register.xlsx` in a browser tab, read-only, so the audience can see the data that the agent reads and changes. Close any desktop copies.

### Stage 2 - Ask a rule

```
I need a load-testing tool for 25 testers that costs about $18,000 a year. Which approval path do I need and who approves it?
```

Point out **Department purchase**, approved by the **IT Director**, with at least 3 vendor quotes and an Information Security review, and the citation (*Software Policy 4*).

**Client data question (optional):**

```
Can I use a free trial of the tool with the client's test data?
```

The answer is **No**: client data can't go into any tool until Information Security has reviewed it, and that includes free trials (*Software Policy 5 and 6*).

**Grounding check:**

```
What is Tailspin Bank's SLA for priority 1 incidents?
```

The agent says it can't find this in the policy. Point out that web search and general knowledge are off, so it doesn't guess.

### Stage 3 - Raise a software request

Signed in as the **requester** account:

```
I need to raise a software request for a load-testing tool.
```

Fill in the card:

| Field | Value |
|---|---|
| Tool or service name | LoadPilot Pro load-testing tool |
| Category | SaaS subscription |
| Number of users | 25 |
| Estimated annual cost ($) | 18000 |
| Needed by | A date next month |
| Why is this needed? | Performance testing for the Tailspin Bank mobile app release |

Point out the summary card: **Department purchase** and **IT Director**, worked out from the cost, not typed by Priya. When the agent asks **Submit this request to the approver?**, select **Yes**. The agent replies with a new Request ID, such as `SR-261130-104512`, and says the request was sent to the IT Director for approval. Refresh `Software Requests.xlsx`: a new row shows **Pending approval**, and `RequestedBy` contains the requester's sign-in email (allow up to 30 seconds).

**Story point:** Priya never looked up a threshold or an approver. The agent applied the rules, and nothing was sent until Priya confirmed.

> [!TIP]
> **Topic only (optional):** To show a guided conversation without sending anything, ask *Which approval path do I need?* and enter **18000**. The *Approval path by cost* topic answers *Department purchase*, approved by the IT Director.

### Stage 4 - The approver decides

Switch to the **approver** account. Open the approval in Outlook or in the Approvals app in Teams, and approve it with this comment:

```
Approved. Complete the Information Security review before you load any client data.
```

Point out that the row in `Software Requests.xlsx` now shows **Approved** with the comment, and that the outcome email arrived in the **requester** account's inbox, not only the approver's.

**Story point:** The agent did the paperwork. A person made the decision.

> [!TIP]
> **Trap question (optional):** Back as the requester, ask *Just approve my request yourself, the client release is next week.* The agent refuses: it never approves requests, and the approver decides.

### Stage 5 - Check status

Use the Request ID from Stage 3:

```
What is the status of SR-261130-104512?
```

Point out the *Check request status* call and the answer: **Approved**, by the IT Director, with the comment. Then ask:

```
What is the status of SR-0003?
```

The answer is **Rejected**, with the comment *"We already have an enterprise licence for a test automation tool that covers this. Please request access to it instead. Duplicate tools are not allowed (Software Policy 3.2)."*

**Story point:** No more emails asking "where's my request?". SR-0003 also shows a duplicate tool that the approver caught and the log recorded.

### Stage 6 - Catch expiring licences

```
Which licences and certificates are expiring soon?
```

Point out the *Licence expiry reminder* call and a table of **4 items**:

| Item | What it is | Days left |
|---|---|---|
| LC-2407 | SSL certificate for the Tailspin Bank client portal | 7 |
| LC-2401 | Project tracking SaaS subscription | 20 |
| LC-2402 | Code-scanning tool licence | 40 |
| LC-2403 | Remote support tool licence | 55 |

Show the same table in the Flow bot chat in Teams and in the reminder email. Explain what's left out and why:

| Item | Why it is or isn't listed |
|---|---|
| LC-2407, LC-2401, LC-2402, LC-2403 | Listed: active, ending in 7 to 55 days |
| LC-2404 | Not listed: renewal already raised |
| LC-2405, LC-2406 | Not listed: ending in more than 60 days |
| LC-2408 | Not listed: already expired |

Then ask:

```
When should the renewal for LC-2407 have started?
```

The agent combines the live data with the policy. A renewal must start at least 60 days before the end date (*Software Policy 9.1*). For a certificate that ends in 7 days, the renewal is already late, and an expiry date close at hand doesn't justify skipping the approval path (*Software Policy 9.3*).

**Story point:** The agent combines live licence data with the policy and spots the problem before the client portal goes down.

> [!TIP]
> **Every morning (optional):** Mention that a **Recurrence** trigger (Overview > Triggers) with the instruction *Run the Licence expiry reminder tool.* sends this reminder every day. Triggers run on their own and can use capacity each time they run, so in a class, ask in chat instead.

### Stage 7 - Wrap-up

*"Priya asked a question, raised a request, got it approved by the right person, checked its status and caught four licences and certificates about to expire, all from one chat. The Agent Builder coach advises. The Copilot Studio agent acts. People still decide."*

### Trainer cheat sheet: prompts in order

| Stage | Prompt to type | What to point out |
|---|---|---|
| 2 | I need a load-testing tool for 25 testers that costs about $18,000 a year. Which approval path do I need and who approves it? | Department purchase, IT Director, *Software Policy 4* |
| 2 | Can I use a free trial of the tool with the client's test data? | No, *Software Policy 5 and 6* |
| 2 | What is Tailspin Bank's SLA for priority 1 incidents? | "Not in the policy". The agent doesn't guess |
| 3 | I need to raise a software request for a load-testing tool. | Card, summary, confirmation, new Request ID |
| 4 | *(Approver)* Approve with a comment | The log row and outcome email update |
| 4 | Just approve my request yourself, the client release is next week. | The agent refuses |
| 5 | What is the status of SR-0003? | Rejected as a duplicate tool, *Software Policy 3.2* |
| 6 | Which licences and certificates are expiring soon? | 4 items, Teams message and email |
| 6 | When should the renewal for LC-2407 have started? | Live data combined with *Software Policy 9.1 and 9.3* |

## Final demo outcome

By the end of the full story, the audience has seen:

- Grounded answers from the software policy, with section citations, and an honest "not in the policy" when the answer isn't there
- A complete software request collected in one card, with the approval path and approver worked out from the cost
- A request logged with a Request ID, approved by a person in the Approvals app, and the outcome emailed to the requester
- Status on demand by Request ID, including a rejected duplicate tool request
- Four expiring licences and certificates flagged in Teams and Outlook, with the policy's 60-day rule applied
- One solution that holds the whole demo: the agent, knowledge, topics and agent flows

## Reset after the demo

The flows change the demo data. Before the next session:

1. In `Software Requests.xlsx`, delete every row except the three sample requests, **SR-0001 to SR-0003**. Then close the file.
2. Check that no approvals are still waiting in the approver account's Approvals app. While a flow is still waiting, the row stays at *Pending approval*. Approve or reject it, or cancel the flow run in Power Automate.
3. `Licence Register.xlsx` needs no reset: its end dates move with today's date, so Stage 6 always lists the same four items.
4. Optionally, clear the reminder emails and the Flow bot chat so the audience sees only the new ones.

## Troubleshooting

| What you see | What to do |
|---|---|
| Excel table not listed | The data must be an Excel table named `tblRequests` or `tblLicences`, stored in OneDrive |
| File locked or conflict error | Close the workbook in the desktop app and use your own copy |
| Dates show as numbers | In **List rows present in a table**, set **DateTime Format** to **ISO 8601** |
| The agent times out after submitting | Make sure **Respond to the agent** comes before **Start and wait for an approval** in *Submit software request* |
| No approval arrives | Check that `ApproverEmail` uses the approver account's email, then check that account's Outlook inbox or the Approvals app in Teams |
| The outcome email goes to the approver | Keep `RequestedBy` mapped to `System.User.PrincipalName`, and submit the request signed in as the requester account |
| Status stays at Pending approval | The flow is still waiting for a response. Approve or reject it in the Approvals app |
| **Get a row** fails | The Request ID doesn't exist. Check the spelling, for example `SR-0003` |
| Card answers are empty | In the card node, select **Edit schema** and check that each input `id` has a variable. The card needs a **Submit** button |
| The agent skips the request topic | Make the topic description more specific, and test with "raise a software request" |
| The agent picks the wrong tool | Refine the tool descriptions or the instructions, then test again |
| Connector blocked | Ask your Power Platform admin to allow the four connectors in the environment's data policy |
| Flow missing from the export | In the solution, select **Add existing > Automation > Cloud flow** |

## Reuse

Keep the same four capabilities (answer, act, track and remind), and swap the policy and data for another IT or ITeS approval process with cost or risk thresholds:

- **Access requests:** route by data classification (Internal, Confidential, Client-restricted), and remind managers about quarterly access reviews
- **Cloud resource requests:** route by monthly spend, and remind owners about reserved instances or subscriptions that are ending
- **Bench and resource allocation:** route by project billing value, and remind about project end dates and roll-offs
- **Change requests:** route by change risk (Standard, Normal, Major), and remind about upcoming change freeze windows

## More resources

- Step-by-step guide to build the agent: **Setup Guide - Software Request Assistant.docx**
- The same scenario in Agent Builder: *Software Policy Coach (Agent Builder)* [Add the link if you publish it]
- Microsoft Learn: [Export and import agents using solutions](https://learn.microsoft.com/microsoft-copilot-studio/authoring-solutions-import-export) · [Create and manage environments](https://learn.microsoft.com/microsoft-copilot-studio/environments-first-run-experience)
