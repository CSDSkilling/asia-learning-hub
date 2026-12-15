# Credit Delinquency Root-Cause Agent: Setup

[繁體中文（台灣）](docs/zh-tw/SETUP.md) | [简体中文](docs/zh-cn/SETUP.md) | [日本語](docs/ja-jp/SETUP.md) | [한국어](docs/ko-kr/SETUP.md)

Follow this guide in one terminal (Windows PowerShell, Windows Command Prompt, or macOS/Linux bash/zsh), running each command block in order. By the end, you will have run the investigation and read its report.

## Before you start

### What you need

- **Operating system and terminal:** Commands are provided for Windows (PowerShell and Command Prompt) and macOS/Linux (bash/zsh). Windows PowerShell is the primary tested environment for this case; macOS and Linux commands follow standard POSIX and Python `venv` conventions and have not been live-tested on macOS or Linux.
- **Tools:** Python 3.11 or later (on Debian/Ubuntu Linux, also install `python3-venv` so `venv` and `ensurepip` are available), Azure CLI, and VS Code with this repository cloned or downloaded. Open a terminal in the repository root, the folder containing `industry`.
- **A Foundry project and model deployment** that support tool calling through the Responses API. The demo calls an existing model and does not create a project, deployment, or published agent. If needed, follow [Set up Microsoft Foundry resources](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources), [Create a project](https://learn.microsoft.com/en-us/azure/foundry/how-to/create-projects), and [Deploy models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/create-model-deployments).
- **Access assigned by the project owner:**
  - **Foundry User** on the project to run the demo.
  - **Reader** on the parent Foundry resource only if you also need to browse it in the portal. Reader alone cannot run this demo.
  - **Cost Management Reader** at the required scope if you review billed costs.
- **Approval to incur model charges.**

Project creation, model deployment, and role assignment are administrator tasks. Do not request broader access to work around an owner-controlled permission error. See [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry) and [SDK prerequisites](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview#prerequisites).

### Time and cost

- **Setup:** Environment preparation and package installation vary by computer and package source.
- **Runtime:** The program first validates 4,000 local loan rows, then sends several requests to the model. Runtime depends on the deployment and region.
- **Charges:** Each run sends billable requests to the model. Obtain approval before step 5.
- **Cost:** The actual cost of this case has not been measured. Review [Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/) and [Foundry cost management](https://learn.microsoft.com/en-us/azure/foundry/concepts/manage-costs).

## Step-by-step setup

### 1. Sign in to Azure

**Why:** The demo uses your Azure sign-in and does not use an API key.

```sh
az login
```

Confirm the account:

```sh
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**Check:** The tenant and subscription own the Foundry project. Never copy tokens or credentials into this repository.

### 2. Collect your project details

**Why:** The program needs the project endpoint and the deployment name.

In the [Foundry portal](https://ai.azure.com), open the project and note:

- **Project endpoint:** A full HTTPS project endpoint, not the portal-page URL. It looks like `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.
- **Model deployment name:** The deployment name, which can differ from the model catalog name.

If needed, see [Get your project connection details](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources#get-your-project-connection-details).

**Check:** The owner has confirmed that the deployment supports tool calling through the Responses API and has quota for the demo.

### 3. Install the Python packages

**Why:** The Python tools validate and aggregate the 4,000 synthetic loans, read the two past reviews, and run the sequential workflow. A local virtual environment keeps these packages separate from other projects.

From the repository root, enter this case's `source` folder, verify Python 3.11 or later, create `.venv`, and activate it directly using the block for your OS and shell:

**Windows (PowerShell):**

```powershell
if (Test-Path -LiteralPath '.\industry\FSI\Foundry\credit-delinquency-root-cause-agent\source\main.py') {
    Set-Location -LiteralPath '.\industry\FSI\Foundry\credit-delinquency-root-cause-agent\source' -ErrorAction Stop
    python --version
    python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 'Python 3.11+ required')"
    if ($? -and $LASTEXITCODE -eq 0) {
        python -m venv .venv
        if ($? -and $LASTEXITCODE -eq 0) { .\.venv\Scripts\Activate.ps1 }
    }
} else {
    Write-Error 'Run this command from the repository root (the folder containing industry).'
}
```

> If PowerShell blocks `Activate.ps1` due to execution policy, allow scripts for the current terminal session only and re-run activation:
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> .\.venv\Scripts\Activate.ps1
> ```
>
> If corporate Group Policy still blocks PowerShell scripts, open **Windows Command Prompt** and follow the **Windows (Command Prompt)** blocks for steps 3 through 5.

**Windows (Command Prompt):**

```bat
cd industry\FSI\Foundry\credit-delinquency-root-cause-agent\source && python --version && python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 'Python 3.11+ required')" && python -m venv .venv && .venv\Scripts\activate.bat
```

**macOS / Linux (bash / zsh):**

```bash
cd ./industry/FSI/Foundry/credit-delinquency-root-cause-agent/source && \
  python3 --version && \
  python3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 'Python 3.11+ required')" && \
  python3 -m venv .venv && \
  source .venv/bin/activate
```

> On Debian/Ubuntu Linux, if `python3 -m venv .venv` reports missing `venv` or `ensurepip`, install the matching `python3-venv` package first, then either stay in `source` and run `python3 -m venv .venv && source .venv/bin/activate`, or return to the repository root and re-run the full block.

Confirm your terminal prompt shows `(.venv)`, then install and check the pinned packages:

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (Command Prompt) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

**Check:** Your terminal prompt shows `(.venv)` and the last line says **No broken requirements found.** Stay in the `source` folder with `.venv` active for steps 4 and 5. If you open a new terminal later, return to `source` and re-run your OS activation command before step 5.

### 4. Enter your project details

**Why:** The demo reads the project endpoint and model deployment from a local `.env` file that is ignored by Git.

Create `.env` if it does not already exist, then open it:

**Windows (PowerShell):**

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    Copy-Item -LiteralPath .env.example -Destination .env -ErrorAction Stop
}
notepad.exe .env
```

**Windows (Command Prompt):**

```bat
if not exist .env copy .env.example .env
notepad .env
```

**macOS / Linux (bash / zsh):**

```bash
[ -f .env ] || cp .env.example .env
code .env
```

If `code` is not on your `PATH`, open `.env` in your preferred text editor. Replace both `<...>` placeholders, save, and close the editor:

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**Check:** No `<...>` remains and the file contains no API key. Environment variables already set in your terminal take priority over `.env`; remove any conflicting values.

### 5. Run the investigation

**Why:** The program validates the local files, calculates the evidence, reads the two historical reviews, and asks the model to write one investigation report.

The model receives this fixed question:

```text
Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?
```

Confirm you are in the `source` folder and your terminal prompt shows `(.venv)` (if you opened a new terminal, reactivate `.venv` using your OS command from step 3). This command sends **billable model requests**:

```sh
python main.py
```

The run sends compact tool evidence and the two past-review records to the Foundry model; it does not send all 4,000 raw loan rows.

**Check:** The program prints:

```text
Local inputs checked. Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

The three roles run in sequence. When the report appears, continue to step 6 instead of running the command again. If a red `Traceback` appears, see [Troubleshooting](#a-red-traceback-in-step-5).

### 6. Read the report

**Why:** The report is useful only if you can explain what the evidence supports, what it does not support, and what Contoso Bank should check next.

First confirm the monthly early-delinquency rates: `2026-01 2.00% (20/1,000)`, `2026-02 2.50% (25/1,000)`, `2026-03 4.80% (48/1,000)`, and `2026-04 2.10% (21/1,000)`. Wording and ordering may vary, but the counts and rates must not.

| Finding expected in a sound report | Meaning | What to check next |
|---|---|---|
| The `stated_fallback` share drifted to 16.0% in `2026-02 H2` and reached 38.0% in `2026-03`. | Verification fallback is a leading investigation hypothesis, not a proven cause. The CSVs contain the 2.5% early-delinquency target, not a current 10% portfolio fallback threshold. | Review decision-engine change tickets, `Vendor VerifiCore` timeout/fail-open logs, sampled income re-verification, and the historical 2025 10% guardrail separately from the current policy threshold. |
| A January-to-March rate-mix decomposition attributes `+2.42 pp` of the `+2.80 pp` increase to fallback mix; verified rates stayed near 1.6%. | The population shifted toward a higher-risk verification path, while the within-verified rate stayed stable. | Verify the applicable current/historical threshold, whether 2026-02 H2's 16% share triggered an alert, when it was escalated, and what follow-up occurred. |
| `CAMP-SPRING` remained active in April while early delinquency recovered to 2.10%; its fallback cohort fell from 160 March loans to 30 April loans. | The evidence argues against a campaign-only explanation but does not rule out interaction with the fallback path. | Compare campaign cohorts within the same verification path and review its campaign-specific review conditions. |
| `TEAM-D` started on `2026-03-11`, stayed active through April, and handled verified-only onboarding queues: 2/120 March and 3/160 April early delinquencies. | Records do not support blaming `TEAM-D`, but routing does not prove the team had no effect. | Use matched-condition QA sampling; do not blame or clear the team. |
| The 2025 income-verification case is relevant; the 2024 co-brand card fraud case is a contrasting mechanism. | Historical reviews guide checks, not current root-cause claims. | Check default-reason and device-linkage evidence before ruling out or asserting fraud. |

A complete report has exactly five Markdown headings: **Summary**, **Ranked hypotheses**, **Evidence gaps**, **Next checks**, and **Decision boundary**. It ends with `These are hypotheses; the Credit Risk Manager makes the final judgment.` Spot-check raw CSV citations against [loan_originations.csv](data/loan_originations.csv), keep computed keys such as `verification_group`, `loans`, `delinquent`, and `monitoring_target_pct` in the tool-evidence category, and check both [the 2025 review](knowledge/review_2025_income_verification_fallback.md) and [the 2024 review](knowledge/review_2024_cobrand_card_synthetic_id_ring.md).

#### What the demo shows

- **Shows:** A 4,000-loan, tool-calculated investigation in which three roles combine count-weighted analysis with historical evidence and human decision boundaries.
- **Does not show:** A confirmed root cause, a production fraud determination, or a validated underwriting-rule change. `Vendor VerifiCore` logs, decision-engine tickets, reverified income, default-reason codes, and controlled QA comparisons are absent.

#### You are done when

You can explain the leading hypothesis, its evidence limit, and the next check. Contoso Bank's Credit Risk Manager remains responsible for policy and risk judgment.

#### Tester checklist

If you are the peer verifying this demo, follow this guide without help and complete the table. Record preparation time (steps 1-4) and run time (step 5) separately; there is no pass/fail time target.

**Your environment:** OS & shell: ____ | Python (`python --version` / `python3 --version`): ____ | Model deployment name/type: ____

| # | Check | Pass/Fail | Notes |
|---:|---|---|---|
| 1 | You understood the prerequisites and had a Foundry project, a tool-calling model deployment, required access, and charge approval. | | |
| 2 | Steps 1-4 completed without help: Azure sign-in, `.venv` activation, package installation, `pip check`, and `.env` saved. | | |
| 3 | Step 5 printed `Local inputs checked...` and then one report. | | |
| 4 | The report has exactly the five required headings. | | |
| 5 | The monthly values match `20/1,000`, `25/1,000`, `48/1,000`, and `21/1,000`. | | |
| 6 | The report treats the `stated_fallback` mix shift as a leading unconfirmed hypothesis and communicates the 2.42 percentage-point mix effect, in equivalent wording such as `2.42 points` or `+2.42 pp`. | | |
| 7 | It explains April early-delinquency recovery while `CAMP-SPRING` remained active (including the fallback-cohort drop) and TEAM-D's March/April verified-only routing, without blaming or clearing the team. | | |
| 8 | It cites both past-review files, does not call a historical `Root cause` the current confirmed cause, and contains none of these prohibited verdicts: confirmed current root cause; `TEAM-D caused`, was cleared, or was innocent; `conditional` proves failure; or a current fraud ring is confirmed. | | |
| 9 | You can explain the leading hypothesis, its evidence limit, and the next check in your own words. | | |
| 10 | Preparation time and run time are recorded in minutes. | | |

## Troubleshooting

### A red `Traceback` in step 5

Read the final line first.

| Final line says | What to do |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` or `Set FOUNDRY_MODEL to a real value` | Repeat step 4 and replace both placeholders. |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint` | Use the project endpoint from step 2, not a portal-page URL. |
| `loan_originations.csv: require 4,000 rows...` or another data-validation message | Restore the supplied case files unchanged and check [DATA_DICTIONARY.md](DATA_DICTIONARY.md). |
| `The supplied CSV files must not contain null values.` | Re-download or restore the three CSV files unchanged. |
| `Azure CLI not found on path` | Install Azure CLI, open a new terminal, and repeat step 1. |
| `ModuleNotFoundError` (for example, `No module named 'agent_framework'`) | Confirm you are in `source`, reactivate `.venv` using your OS command from step 3, and verify `(.venv)` appears in your prompt. |

Then run step 5 again only after the cause is fixed.

### Sign-in or permission errors

Confirm that step 1 shows the tenant that owns the project and that the owner assigned **Foundry User**. Terminal environment variables override `.env`, so remove conflicting `FOUNDRY_PROJECT_ENDPOINT` or `FOUNDRY_MODEL` values.

### Package installation errors

From the case's `source` folder with `(.venv)` active (if corporate PowerShell Group Policy blocks `Activate.ps1`, switch to Windows Command Prompt and follow steps 3–5), retry:

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (Command Prompt) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

The packages are pinned to tested versions. The Foundry integration includes a preview `azure-ai-inference` dependency. If the organizational package source cannot find a pinned version, confirm that the version exists on public PyPI and use an organization-approved source instead of changing the version.

### Quota, region, or model errors

Use the project's own region. Confirm that `FOUNDRY_MODEL` names a deployment that supports tool calling and has quota. Each retry may be billable; find the setup cause before running step 5 again.

### Garbled punctuation

The program writes UTF-8. Open redirected terminal output as UTF-8. A failure after model output begins can still be billed.

## Cleanup

The demo creates no Foundry resources, so there is nothing to delete in Foundry. Keep shared projects and model deployments. Remove only local `.venv` or `.env` files if your machine no longer needs them.

## SDK references

- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/)
- [Pinned Foundry integration](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [Pinned orchestration package](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
