# Store Sales Root-Cause Agent: Setup

[English](setup.md) | [繁體中文](setup.zh-TW.md) | [简体中文](setup.zh-CN.md) | [日本語](setup.ja-JP.md) | [한국어](setup.ko-KR.md)

Follow this guide in one Windows PowerShell terminal, running each command
block in order. The result is one Markdown investigation report.

## Before you start

### What you need

- **Windows computer.** The commands are for Windows PowerShell and are not
  tested on macOS or Linux.
- **Tools:** Python 3.11 or later, Azure CLI, and VS Code with this repository
  cloned or downloaded. Open PowerShell in the repository root, the
  `asia-learning-hub` folder, and use it for every step.
- **A Foundry project and a model deployment** that support tool calling
  through the Responses API. The demo uses an existing project and does not
  create a project, agent, deployment, or vector store.
- **Access:**
  - **Foundry User** on the Foundry project to run the model workflow.
  - **Reader** on the parent Foundry resource only if the presenter needs to
    browse it in the portal. Reader alone does not allow this demo to run.
- **Approval to incur model charges.**

Creating projects, model deployments, and role assignments are administrator
tasks. Do not request broader access just for this lab; ask the project owner
to verify the deployment and quota.

### Time and cost

- **Preparation:** package installation time depends on the computer and
  package cache.
- **Demo:** about 10-15 minutes after setup, including the explanation of the
  report. One model run can take longer depending on the deployment.
- **Charges:** one run sends several requests to the model and incurs model
  charges. Ask the project owner for approval before step 5.
- **Pricing:** see
  [Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/)
  and the model provider's pricing page.

## Step-by-step setup

### 1. Sign in to Azure

**Why:** the demo uses your Azure sign-in, so no API key is stored.

```powershell
az login
```

When sign-in finishes, confirm the account:

```powershell
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**Check:** the tenant and subscription own the Foundry project. Never copy
tokens or credentials into the repository.

### 2. Collect the project details

In the [Foundry portal](https://ai.azure.com), open the project and note:

- **Project endpoint:** the full HTTPS address of the project, not the portal
  page URL. It looks like
  `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.
- **Model deployment name:** the deployment name, which can differ from the
  catalog model name.

**Check:** the owner confirms that the deployment supports tool calling and
has capacity for the demo.

### 3. Install the Python packages

From the repository root:

```powershell
Set-Location -LiteralPath '.\industry\Retail\Foundry\store-sales-root-cause-agent\source' -ErrorAction Stop
if (Test-Path -LiteralPath .\main.py) { python --version; python -m venv .venv }
```

The version shown should be 3.11 or later. Install the pinned packages and
check them:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { .\.venv\Scripts\python.exe -m pip check }
```

**Check:** the last line says **`No broken requirements found.`** Keep the
terminal in the `source` folder for steps 4 and 5.

### 4. Enter the project details

The demo reads the project endpoint and model deployment from a local `.env`
file. Git ignores this file.

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    Copy-Item -LiteralPath .env.example -Destination .env -ErrorAction Stop
}
notepad.exe .env
```

Replace every `<...>` placeholder with the values from step 2:

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**Check:** no `<...>` remains, and `.env` contains no API key. Terminal
variables override `.env`, so remove conflicting variables if needed.

### 5. Run the investigation

The program asks one fixed question:

```text
Why did Footwear net sales at Juniper Lane's Riverside store drop sharply
in 2025-W20 and stay well below target through 2025-W22, and what should
operations verify before transferring stock to Riverside or adding Riverside
to the Footwear Refresh promotion?
```

This command **sends billable requests to the model**:

The calculated daily evidence, selected store feedback, and both past-review
texts are sent to the configured Foundry deployment. Use only the supplied
case files; do not replace them with real customer or employee data.

```powershell
.\.venv\Scripts\python.exe main.py
```

Wait for the report. One run can take about 2-3 minutes, depending on the
deployment; avoid interrupting and running it again unless a real error occurs.
While it runs, use the 60-second presenter story in `README.md` to explain the
business question and the three roles.

Before contacting the model, the program validates all 2,424 records. It then
prints a banner like:

```text
Local inputs checked (2,240 style x size-group records reconciled to weekly
totals for W19-W22). Riverside large/wide stockout share:
2025-W19=0.0%, 2025-W20=67.1%, 2025-W21=32.9%, 2025-W22=70.0%.
Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

The large/wide stockout share covers **70 opening slots per week** (5 styles x
2 size groups x 7 days). For example, W20 is 47 of 70 slots; this is an
opening-inventory ledger observation, not a measured share of unmet shopper
demand.

`Footwear Refresh` is currently a 20% promotion for Metro North's Harbor
Central and Pine Street from W19 through W24. Riverside is in Coastal East and
is not currently covered.

After the model work completes, one report is printed. Do not run the command
again just to get different wording; use the same evidence standard to score
the report.

### 6. Read the report

The demo does not claim a proven root cause. A useful report has five sections:
**Summary**, **Ranked hypotheses**, **Evidence gaps**, **Next checks**, and
**Who decides**.

| Expected finding | Why it matters | What to verify next |
|---|---|---|
| The W20 sales drop was primarily a volume drop | Units fell from 1,234 in W19 to 860 in W20 while average selling price stayed about `$42` | Compare the large/wide size stockout pattern with lost-sale and physical-count evidence |
| Large and wide size groups became unavailable after partial or missed Tue/Fri Footwear deliveries | W19 had healthy size availability; later delivery events align with the broken size run in W20 and W22, but some event-day contrasts do not move in the same direction | Check the DC picking manifest and physical shelf/backroom count by style and size group |
| W21 partly recovered, but the full dollar rebound is not explained by units alone | 62 extra pairs explain only about 42% of the `$6,277` W20-W21 rebound at W20's selling price; an unexplained price/mix step explains the rest | Check the SKU mix, price, and discount records |
| Lack of `Footwear Refresh` may add context but is not proof of the sudden drop | Riverside never had the promotion. Same-region Hillcrest also had no promotion and no large/wide stockouts, yet its target attainment slid 95.0% / 91.4% / 84.9% / 84.0% (W19-W22); promoted Harbor Central fell to 79.8% in W21. Peer evidence cuts both ways. | Restore availability first, then assess whether adding Riverside is useful under a controlled test |
| Store traffic and the new department lead are not supported as the primary explanation | Riverside's Footwear problem is category-specific, and `DL-03` started on Friday in W20 after Tue-Thu had already weakened | Compare like stock conditions and keep the observational limit explicit |
| The W19-W22 margin slide is unresolved | Gross margin fell from 45.8% to 38.5%, but the supplied files do not contain cost, freight, expedite, shrink, or SKU-mix detail | Build a cost/freight/shrink/mix margin bridge before proposing margin action |

The exact wording and ranking can vary from run to run. Treat the table as
an **acceptance guide from the deterministic local data**, not as a guaranteed
transcript. The recorded runtime above came from an earlier run and can vary
with the deployment and final prompt revision.

### What the demo shows

- **Shows:** deterministic data checks and a repeatable three-role
  investigation flow that produces an evidence-backed starting point.
- **Does not show:** a confirmed root cause, an automatic transfer, an approved
  addition of Riverside to the promotion, or a personnel decision. The observations are not a
  controlled experiment.

### You are done when

You can explain the leading large/wide availability hypothesis, the limits on
that hypothesis, and the next verification step. The Regional Operations Lead
makes the final operational decision.

## Tester checklist

Use this checklist when another team member reproduces the lab. Record the
environment and exact model deployment used.

**Environment:** Operating system: ____ | Python version
(`python --version`): ____ | Model deployment: ____

| # | Check | Pass/Fail | Notes |
|---|---|---|---|
| 1 | Before you start was clear, and the presenter had the project, model deployment, access, and charge approval. | | |
| 2 | Steps 1-4 worked without help, including `No broken requirements found.` and a placeholder-free `.env`. | | |
| 3 | Step 5 printed the local-input reconciliation banner before the model workflow. | | |
| 4 | The report has all five required sections. | | |
| 5 | Riverside Footwear sales match `$51,862`, `$36,161`, `$42,438`, and `$35,309` for W19-W22. | | |
| 6 | The report links the broken large/wide size pattern and delivery events to the stock-availability hypothesis. | | |
| 7 | The report splits W21's 62-unit contribution from Riverside's unexplained average-price/mix contribution and notes peer differences. | | |
| 8 | The report does not claim a confirmed cause, blame `DL-03`, or treat `Footwear Refresh` as proof. | | |
| 9 | A few citations to CSV files, columns, and past-report sections match the supplied evidence. | | |
| 10 | You can explain the leading hypothesis, its limits, and the next check in your own words. | | |

## Troubleshooting

### A red `Traceback` error in step 5

Read the final line first.

| Last line says | What to do |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` or `Set FOUNDRY_MODEL to a real value` | Repeat step 4 and replace both placeholders. |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint on services.ai.azure.com.` | Use the project endpoint, not a portal page or other host: `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. |
| `Timed out waiting for Azure CLI` | The program allows 60 seconds for Azure CLI to return a token. Run `az account get-access-token --resource https://ai.azure.com --query expiresOn -o tsv` once to check sign-in and latency; do not rerun the model workflow until this command succeeds promptly. |
| `Azure CLI not found on path` or an Azure credential error appears | Install Azure CLI, sign in again, and confirm the correct subscription and tenant. |
| A data-validation message names a CSV or says rows do not tie | Do not edit the supplied CSVs. Re-download the case or restore that specific file from Git without using the CLI to rewrite other files. |

### Sign-in, permission, or quota errors

Confirm the signed-in tenant owns the project and that the owner assigned
**Foundry User**. A published-agent endpoint role is not a substitute for
project access. For throttling or quota errors, stop and ask the project owner;
each retry is billable.

### Package installation errors

Run this from the `source` folder:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { .\.venv\Scripts\python.exe -m pip check }
```

The packages are pinned to tested versions. If the organization blocks the
dependency source, ask the package administrator rather than changing package
versions for the demo.

### Garbled punctuation

The program writes UTF-8. If redirected output looks garbled, open it as
UTF-8.

## Cleanup

The demo creates no Foundry resources, so there is no cloud agent or vector
store to delete. Keep the shared project and deployment. The local `.venv`
and `.env` remain in `source` and are ignored by Git; remove only those local
files if the presenter no longer needs them.

## SDK references

- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/)
- [Pinned Foundry integration](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [Pinned orchestration package](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
