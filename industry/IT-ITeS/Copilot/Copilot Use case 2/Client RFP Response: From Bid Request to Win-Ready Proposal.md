
# Client RFP Response: From Bid Request to Win-Ready Proposal

The Contoso Digital Services presales team has received a large Request for Proposal (RFP) from Fabrikam Financial Services for Managed Cloud Operations and Service Desk Services. The deadline is tight, the RFP has 45+ requirements across service desk, cloud, security, transition and commercials, and the answers depend on capability documents, SLA standards and bid governance rules spread across several files.

The **Bid Manager** needs to understand what the client is asking for, find compliance gaps early, build a consistent proposal, brief the Bid Review Board for a bid/no-bid decision, and get Subject Matter Experts (SMEs) to close their actions on time.

With Microsoft Copilot, the Bid Manager works across Chat, Excel, Word, PowerPoint and Outlook to analyse the RFP, track compliance and effort, draft the proposal, brief leadership and coordinate SMEs. Copilot supports the team; the Bid Manager and SMEs remain responsible for every commitment, price and compliance statement.

## Pain points and demonstrated benefits

| Pain point | How Copilot helps | Business benefits |
|---|---|---|
| Long RFP documents take days to read and break down. | Copilot Chat summarises the RFP, extracts requirements and evaluation criteria with source grounding. | Faster bid kick-off and less manual reading. |
| Compliance gaps are found late, close to the deadline. | Copilot compares RFP requirements against capability, SLA and governance documents. | Early risk visibility and fewer last-minute surprises. |
| Requirement trackers are messy and effort estimates are hard to read. | Copilot in Excel cleans the tracker and analyses compliance, effort and owner workload. | Evidence-based bid/no-bid and resourcing decisions. |
| Proposal sections are written by many SMEs in different styles. | Copilot in Word drafts the proposal from the template, grounded in approved content. | Consistent, client-focused proposal in less time. |
| Leadership needs a decision, not a 40-page document. | Copilot in PowerPoint turns the analysis into a Bid Review Board deck. | Shorter preparation time and clearer decisions. |
| SME actions lack owners and deadlines. | Copilot in Outlook drafts a structured action email from the bid summary. | Clear accountability and on-time submission. |

## Demo files (all synthetic data)

- **Fabrikam_RFP_Managed_Cloud_and_Service_Desk.docx** – the client RFP: scope, SLAs, security, commercials and evaluation criteria.
- **Contoso_RFP_Requirements_Tracker.xlsx** – 46 requirement rows with section, category, priority, compliance, owner, effort, rate band, due date and status (includes deliberate data quality issues), plus a Rate Card sheet.
- **Contoso_Capability_and_Case_Studies.docx**
- **Contoso_Delivery_Standards_and_SLA_Catalogue.docx**
- **Contoso_Bid_Governance_and_Risk_Guideline.docx**
- **Contoso_Proposal_Template.docx**
- **Contoso_Bid_Review_Template.pptx**

## Demo journey

| Stage | Copilot Experience | Story |
|---|---|---|
| 1. Understand | Copilot Chat | Bring together the RFP, capability, SLA and governance documents to see what the client wants, where Contoso is strong, and where there are gaps. |
| 2. Analyse | Copilot in Excel | Clean the requirements tracker and analyse compliance, effort, owner workload and risk. |
| 3. Respond | Copilot in Word | Draft the proposal and a deviations list using the proposal template. |
| 4. Communicate | Copilot in PowerPoint | Convert the bid summary into a Bid Review Board deck for a bid/no-bid decision. |
| 5. Coordinate | Copilot in Outlook | Draft action requests to SMEs, Pricing, Delivery and Legal. |

## Stage 1 - Understand in Copilot Chat

Attach all Word files and run the following prompts:

```
Using the attached RFP, capability document, SLA catalogue and bid governance guideline, summarise this opportunity for a Bid Manager. Include the client's objectives, scope, key dates, service levels and evaluation criteria with their weights. Include citations to the source files.
```

```
Compare the RFP requirements with our capability document and SLA catalogue. Separate your findings into what we fully meet, what we partly meet and what we do not meet today. For each gap, say which governance rule it triggers. Do not make pricing or legal commitments.
```

```
Based on the evaluation criteria, suggest three win themes for our proposal, each backed by evidence from our case studies.
```

```
Create a checklist for tomorrow's bid kick-off call. Include clarification questions to send to the client before 5 December, gaps to escalate, and a suggested owner for each item.
```

## Stage 2 - Analyse in Excel

Open Excel file **Contoso_RFP_Requirements_Tracker.xlsx**.

**Detect and clean data issues**

```
Review the data in this table and identify data quality issues such as inconsistent category or priority names, missing owners or compliance values, duplicate requirement IDs, wrong date formats and out-of-range effort values. Create a review table showing the row, column, issue and recommended handling. Do not change the source data yet.
```

**Analyse data**

```
Show the number of requirements by category and by compliance status, ordered from highest to lowest.
```

```
What percentage of Mandatory requirements are Fully Compliant? List every Mandatory requirement that is Partial or Not Compliant, with its owner and risk notes.
```

```
Show total effort in person-days by owner and by status. Which owners have the most open work and the earliest due dates?
```

```
Using the Rate Card sheet, calculate the estimated cost and price for each requirement based on effort and rate band, and the overall gross margin.
```

**Other analysis and data visualisation**

- Create a PivotTable with Category in rows, Compliance in columns, and count of Req ID as values. Add Priority and Owner SME as filters.
- Add a "Bid Risk" column with value High, Medium or Low: High for Mandatory requirements that are Not Compliant, Medium for Mandatory requirements that are Partial, and Low for everything else.
- Highlight rows where the due date is before 5 December 2026 and status is not Complete in light red.
- Create a bar chart of effort by owner, split by status.
- Create a heatmap of Category against Compliance showing requirement count.

## Stage 3 - Respond in Word

**Create draft**

Open **Contoso_Proposal_Template.docx**, attach the RFP, capability document and SLA catalogue, and run:

```
Using this template, draft a proposal response to the attached Fabrikam RFP. Write a client-focused executive summary with three win themes, a solution overview, a transition plan for 90 days, and a governance model. Use only facts from our capability document and case studies.
```

Save the file as "**Fabrikam Proposal Draft.docx**".

**Create bid summary**

```
Using the attached RFP, SLA catalogue, bid governance guideline and the Excel analysis, draft a two-page bid summary for the Bid Review Board covering opportunity overview, compliance position, key gaps, commercial risks, governance rules triggered, and a recommendation with conditions.
```

Save the file as "**Fabrikam Bid Summary.docx**".

**Refine**

```
Rewrite the executive summary so it speaks to the client's business outcomes, not our internal processes. Keep it under 300 words, avoid jargon and do not promise anything beyond our SLA catalogue.
```

```
Create a "Deviations and Clarifications" table listing each Partial or Not Compliant requirement, our proposed alternative, and any extra cost or approval needed.
```

**Demonstrate following features:**

- Improve the document with "Edit with Copilot"
- Under the document in "Chat only" mode, ask: "Which statements in this proposal are not supported by our capability document?"
- Review the document and identify areas for improvement

## Stage 4 - Communicate in PowerPoint

**Create draft**

Open **Contoso_Bid_Review_Template.pptx**. Run the prompt with attached "**Fabrikam Bid Summary.docx**".

```
Create a five-slide Bid Review Board presentation from the attached summary: 1) opportunity and fit, 2) compliance position, 3) key risks and gaps, 4) commercials and margin, and 5) recommendation and decisions required. Use concise titles that state the takeaway. Use the format and styles in this presentation.
```

**Review and refine**

```
Review this deck as if you were the Bid Review Board chair. Identify what is unclear, too detailed or missing. Recommend changes that strengthen the evidence, risks, recommendation and decisions required.
```

**Demonstrate following features:**

- Add a slide
- Summarize the deck
- Review the deck and identify areas for improvement

## Stage 5 - Coordinate in Outlook

**Create draft**

Run the prompt with attached "**Fabrikam Bid Summary.docx**".

```
Draft an email to the Delivery Head, Pricing, Security, Legal and the Automation Practice. Summarise the bid status and ask each team to confirm its action: Delivery to approve the 15-minute P1 response, Pricing to confirm margin and the 5% productivity savings, Security to confirm in-country disaster recovery, Legal to review the 60-day payment terms and service credit cap, and Automation to confirm the 30% L1 automation commitment.
```

**Review and refine**

```
Make the email concise and action-oriented. Add a table with team, requested action, deadline and evidence required. Ask that blockers be escalated before 8 December.
```

**Demonstrate following features:**

- Auto rewrite
- Get coaching
- Prepare for future meeting
- Settings for Personalization, Draft Instructions

## Responsible use

- Copilot drafts and summarises; the Bid Manager and SMEs approve every commitment, price and compliance statement.
- Check every compliance claim against approved capability and SLA documents before submission.
- Use only synthetic or approved data; do not paste real client confidential information into unapproved tools.

## Final demo outcome

By the end of the story, the Bid Manager has produced:

- A grounded summary of the RFP, win themes and compliance gaps.
- A cleaned and analysed requirements tracker showing compliance, effort, owner workload and margin.
- A consistent, client-focused proposal draft and a bid summary.
- A Bid Review Board deck focused on risks and decisions.
- A ready-to-review Outlook message with clear owners and deadlines.

## Quick test options

| Option | What you need | What you can test | How to start |
|---|---|---|---|
| 1. Copilot Chat (fastest) | Any work account with Microsoft 365 | Stage 1 by uploading the Word files; parts of Stage 2 by uploading the Excel file | Sign in at https://copilot.cloud.microsoft and attach the files |
| 2. Copilot in Outlook | Any work account with Microsoft 365 | Stage 5 | Open Outlook, select Copilot, attach the bid summary |
| 3. Microsoft 365 Copilot licence | Licence assigned by your admin | All five stages, including Copilot inside Word, Excel and PowerPoint | Save files to OneDrive, open each in the Microsoft 365 app |
| 4. Personal Microsoft 365 plan | Microsoft 365 Personal, Family or Premium (subscription owner) | Most stages with usage limits | Sign in at https://www.microsoft365.com |
| 5. Demo tenant | Partner or Microsoft demo environment with Copilot | Full end-to-end demo for customers | Upload the demo pack to OneDrive in the demo tenant |

**Check your access:** sign in at https://copilot.cloud.microsoft and look at the label under your name: *Copilot Chat (Basic)*, *M365 Copilot (Basic)* or *M365 Copilot (Premium)*. This tells you where you can use Copilot.

**15-minute quick test:** upload the four Contoso/Fabrikam Word files to Copilot Chat, run the first two Stage 1 prompts, then upload the Excel file and run the "Mandatory requirements" prompt.
