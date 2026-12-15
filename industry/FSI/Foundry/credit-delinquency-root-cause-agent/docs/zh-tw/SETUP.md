# Credit Delinquency Root-Cause Agent：設定

[English](../../SETUP.md) | [繁體中文（台灣）](../zh-tw/SETUP.md) | [简体中文](../zh-cn/SETUP.md) | [日本語](../ja-jp/SETUP.md) | [한국어](../ko-kr/SETUP.md)

請在同一個終端機（Windows PowerShell、Windows 命令提示字元或 macOS/Linux bash/zsh）中依照本指南操作，依序執行每個命令區塊。完成後，您將已執行調查並讀取其報告。

## 開始前

### 您需要準備的項目

- **作業系統與終端機：** 本指南提供 Windows（PowerShell 與命令提示字元）以及 macOS/Linux（bash/zsh）的命令。Windows PowerShell 是此案例的主要測試環境；macOS 和 Linux 命令遵循標準 POSIX 與 Python `venv` 慣例，但尚未在 macOS 或 Linux 上實際測試。
- **工具：** Python 3.11 或更新版本（在 Debian/Ubuntu Linux 上，另請安裝 `python3-venv`，以便使用 `venv` 與 `ensurepip`）、Azure CLI，以及已複製或下載此存放庫的 VS Code。請在存放庫根目錄（也就是包含 `industry` 的資料夾）開啟終端機。
- **Foundry 專案與模型部署：** 必須支援透過 Responses API 進行工具呼叫。此示範會呼叫既有模型，不會建立專案、部署或已發佈的 agent。如有需要，請參閱 [Set up Microsoft Foundry resources](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources)、[Create a project](https://learn.microsoft.com/en-us/azure/foundry/how-to/create-projects) 和 [Deploy models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/create-model-deployments)。
- **專案擁有者指派的存取權限：**
  - 專案上的 **Foundry User**，以執行示範。
  - 僅當您也需要在入口網站瀏覽時，才需要上層 Foundry 資源的 **Reader**。單獨的 Reader 無法執行此示範。
  - 若要檢閱計費成本，則需要指定範圍內的 **Cost Management Reader**。
- **產生模型費用的核准。**

建立專案、部署模型和指派角色都是管理員工作。請勿為了繞過由擁有者控制的權限錯誤而要求更高權限。請參閱 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry) 和 [SDK prerequisites](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview#prerequisites)。

### 時間與成本

- **設定：** 環境準備與套件安裝所需時間會因電腦和套件來源而異。
- **執行時間：** 程式會先驗證 4,000 筆本機貸款資料列，再向模型傳送多個要求。執行時間取決於部署和區域。
- **費用：** 每次執行都會向模型傳送計費要求。開始步驟 5 前請先取得核准。
- **成本：** 尚未衡量此案例的實際成本。請檢閱 [Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/) 和 [Foundry cost management](https://learn.microsoft.com/en-us/azure/foundry/concepts/manage-costs)。

## 逐步設定

### 1. 登入 Azure

**原因：** 此示範使用您的 Azure 登入，不使用 API 金鑰。

```sh
az login
```

確認帳戶：

```sh
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**檢查：** 租用戶與訂閱擁有 Foundry 專案。切勿將權杖或認證資料複製到此存放庫。

### 2. 收集專案詳細資料

**原因：** 程式需要專案端點和部署名稱。

在 [Foundry portal](https://ai.azure.com) 中開啟專案並記下：

- **專案端點：** 完整的 HTTPS 專案端點，而非入口網站頁面 URL。格式類似 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。
- **模型部署名稱：** 部署名稱，可能與模型目錄名稱不同。

如有需要，請參閱 [Get your project connection details](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources#get-your-project-connection-details)。

**檢查：** 擁有者已確認部署支援透過 Responses API 進行工具呼叫，且具備執行此示範所需的配額。

### 3. 安裝 Python 套件

**原因：** Python 工具會驗證並彙總 4,000 筆合成貸款、讀取兩份過往審查，並執行循序工作流程。本機虛擬環境可將這些套件與其他專案分開。

從存放庫根目錄進入此案例的 `source` 資料夾，確認 Python 版本為 3.11 或更新版本、建立 `.venv`，並使用適合您作業系統與 Shell 的命令區塊直接啟用：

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

> 如果 PowerShell 因執行原則封鎖 `Activate.ps1`，請僅針對目前終端機工作階段允許執行指令碼，然後重新執行啟用命令：
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> .\.venv\Scripts\Activate.ps1
> ```
>
> 如果公司群組原則仍封鎖 PowerShell 指令碼，請開啟 **Windows 命令提示字元**，並依照步驟 3 至 5 中的 **Windows (Command Prompt)** 命令區塊操作。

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

> 在 Debian/Ubuntu Linux 上，如果 `python3 -m venv .venv` 顯示缺少 `venv` 或 `ensurepip`，請先安裝相符的 `python3-venv` 套件，接著留在 `source` 資料夾執行 `python3 -m venv .venv && source .venv/bin/activate`，或回到存放庫根目錄重新執行完整區塊。

確認終端機提示字元顯示 `(.venv)`，然後安裝並檢查鎖定的套件：

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (Command Prompt) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

**檢查：** 終端機提示字元顯示 `(.venv)`，且最後一行顯示 **No broken requirements found.** 在步驟 4 和 5 中，請持續停留於 `source` 資料夾並啟用 `.venv`。如果稍後開啟新的終端機，請返回 `source` 並在步驟 5 前重新執行適合您作業系統的啟用命令。

### 4. 輸入專案詳細資料

**原因：** 示範會從 Git 忽略的本機 `.env` 檔案讀取專案端點與模型部署。

若 `.env` 尚不存在請建立，然後開啟：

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

如果 `code` 不在您的 `PATH` 中，請以慣用的文字編輯器開啟 `.env`。取代兩個 `<...>` 預留位置，儲存後關閉編輯器：

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**檢查：** 不得留有 `<...>`，且檔案不得包含 API 金鑰。終端機中已設定的環境變數優先於 `.env`；請移除任何衝突值。

### 5. 執行調查

**原因：** 程式會驗證本機檔案、計算證據、讀取兩份歷史審查，並要求模型撰寫一份調查報告。

模型會收到以下固定問題：

```text
Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?
```

確認您位於 `source` 資料夾，且終端機提示字元顯示 `(.venv)`（如果開啟了新的終端機，請使用步驟 3 中適合您作業系統的命令重新啟用 `.venv`）。此命令會傳送**計費模型要求**：

```sh
python main.py
```

執行會將精簡的工具證據與兩份過往審查傳送到 Foundry 模型；不會送出全部 4,000 筆原始貸款資料列。

**檢查：** 程式會列出：

```text
Local inputs checked. Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

三個角色會依序執行。報告出現後，請繼續步驟 6，不要再次執行命令。若出現紅色 `Traceback`，請參閱下方的「疑難排解」。

### 6. 讀取報告

**原因：** 唯有您能說明證據支持什麼、不支持什麼，以及 Contoso Bank 接下來應檢查什麼，這份報告才有用途。

請先確認每月早期逾放率：`2026-01 2.00% (20/1,000)`、`2026-02 2.50% (25/1,000)`、`2026-03 4.80% (48/1,000)` 和 `2026-04 2.10% (21/1,000)`。措辭與排序可以不同，但筆數與比率不得不同。

| 健全報告中預期的發現 | 意義 | 下一步檢查 |
|---|---|---|
| `stated_fallback` 比例在 `2026-02 H2` 增至 16.0%，並在 `2026-03` 達到 38.0%。 | 驗證 fallback 是首要調查假說，但不是已證實的原因；CSV 有 2.5% 早期逾放目標，沒有本行的 10% 全公司 fallback 門檻。 | 檢視決策引擎變更工單、`Vendor VerifiCore` 逾時／fail-open 記錄、抽樣收入重新驗證，以及 2025 歷史 10% 參考線與現行門檻的差異。 |
| 1 月至 3 月的比率與組合分解，將 `+2.80 pp` 增幅中的 `+2.42 pp` 歸因於 fallback 組合；已驗證比率維持在約 1.6%。 | 母體轉向風險較高的驗證路徑，而已驗證群組內的比率保持穩定。 | 查明 `2026-02 H2` 是否已依當時門檻升級處理、何時升級，以及後續處置為何。 |
| `CAMP-SPRING` 於 `2026-03-02` 開始，且在早期逾放於 4 月回復至 2.10% 時仍持續進行；其 fallback 群組從 3 月 160 筆降至 4 月 30 筆。 | 證據不支持只由活動解釋，但尚未排除其與 fallback 路徑的交互作用。 | 比較相同驗證路徑內的活動樣本群，並檢查活動專屬 review 條件。 |
| `TEAM-D` 於 `2026-03-11` 開始，在 4 月仍持續運作，並處理僅限已驗證收入的導入佇列：3 月 `2/120`、4 月 `3/160`。 | 記錄不支持歸咎 `TEAM-D`，但路由方式也無法證明該團隊毫無影響。 | 使用條件相符的 QA 抽樣；不要歸咎或排除該團隊的責任。 |
| 2025 年收入驗證案例具有關聯性；2024 年聯名卡詐欺案例則是對照機制。 | 歷史審查用於引導檢查，不能作為目前根因主張。 | 在排除或主張詐欺前，檢查違約原因與裝置關聯證據。 |

一份完整報告恰好有五個 Markdown 標題：**Summary**、**Ranked hypotheses**、**Evidence gaps**、**Next checks** 和 **Decision boundary**。報告必須以這個英文句子作結：`These are hypotheses; the Credit Risk Manager makes the final judgment.` 請用 [loan_originations.csv](../../data/loan_originations.csv) 抽查原始 CSV 欄位，並把 `verification_group`、`loans`、`delinquent` 與 `monitoring_target_pct` 視為計算後的 tool evidence 欄位；同時對照 [2025 年審查](../../knowledge/review_2025_income_verification_fallback.md) 與 [2024 年審查](../../knowledge/review_2024_cobrand_card_synthetic_id_ring.md)。

#### 示範所呈現的內容

- **會呈現：** 一項涵蓋 4,000 筆貸款、由工具計算的調查，其中三個角色結合筆數加權分析、歷史證據與人類決策邊界。
- **不會呈現：** 已確認的根因、正式環境詐欺判定或經驗證的授信核准規則變更。缺少 `Vendor VerifiCore` 記錄、決策引擎工單、重新驗證的收入、違約原因代碼和受控 QA 對照。

#### 完成條件

您能說明首要假說、其證據限制及下一項檢查。Contoso Bank 的 Credit Risk Manager 仍負責政策與風險判斷。

#### Tester Checklist

若您是驗證此示範的同事，請不借助協助地依照本指南操作並填寫表格。請分別記錄準備時間（步驟 1-4）與執行時間（步驟 5）；沒有通過／不通過的時間目標。

**您的環境：** OS 與 Shell：____ | Python（`python --version` / `python3 --version`）：____ | 模型部署名稱／類型：____

| # | 檢查 | 通過／不通過 | 備註 |
|---:|---|---|---|
| 1 | 您了解先決條件，並具備 Foundry 專案、支援工具呼叫的模型部署、所需存取權限及費用核准。 | | |
| 2 | 無須協助即完成步驟 1-4：Azure 登入、`.venv` 啟用、套件安裝、`pip check` 和 `.env` 儲存。 | | |
| 3 | 步驟 5 列出 `Local inputs checked...`，接著列出一份報告。 | | |
| 4 | 報告恰好包含五個必要標題。 | | |
| 5 | 每月數值符合 `20/1,000`、`25/1,000`、`48/1,000` 和 `21/1,000`。 | | |
| 6 | 報告將 `stated_fallback` 組合變化識別為未確認的首要假說，並以等價措辭傳達 2.42 個百分點的組合效應（例如 `2.42 percentage points` 或 `+2.42 pp`）。 | | |
| 7 | 報告說明 4 月早期逾放回復、`CAMP-SPRING` 持續運作且 fallback 量下降，以及 TEAM-D 3／4 月僅處理已驗證收入的路由，但不歸咎或排除該團隊的責任。 | | |
| 8 | 報告引用兩份過往審查，未把歷史 `Root cause` 稱為目前已確認原因，且不包含這些禁止定論：已確認當期根因；`TEAM-D caused`／`TEAM-D is cleared`／`TEAM-D is innocent`；`conditional` 證明失敗；或已確認現行 fraud ring。 | | |
| 9 | 您能以自己的話說明首要假說、其證據限制及下一項檢查。 | | |
| 10 | 準備時間與執行時間皆以分鐘記錄。 | | |

## 疑難排解

### 步驟 5 出現紅色 `Traceback`

請先閱讀最後一行。

| 最後一行顯示 | 處理方式 |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` 或 `Set FOUNDRY_MODEL to a real value` | 重做步驟 4 並取代兩個預留位置。 |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint` | 使用步驟 2 的專案端點，而非入口網站頁面 URL。 |
| `loan_originations.csv: require 4,000 rows...` 或其他資料驗證訊息 | 還原未變更的案例檔案，並檢查英文版 [DATA_DICTIONARY.md](../../DATA_DICTIONARY.md)。 |
| `The supplied CSV files must not contain null values.` | 重新下載或還原未變更的三個 CSV 檔案。 |
| `Azure CLI not found on path` | 安裝 Azure CLI、開啟新的終端機，並重做步驟 1。 |
| `ModuleNotFoundError`（例如 `No module named 'agent_framework'`） | 確認您位於 `source`，使用步驟 3 中適合您作業系統的命令重新啟用 `.venv`，並確認提示字元顯示 `(.venv)`。 |

確認並修正原因後，才再次執行步驟 5。

### 登入或權限錯誤

確認步驟 1 顯示擁有專案的租用戶，且擁有者已指派 **Foundry User**。終端機環境變數會覆寫 `.env`，因此請移除衝突的 `FOUNDRY_PROJECT_ENDPOINT` 或 `FOUNDRY_MODEL` 值。

### 套件安裝錯誤

從案例的 `source` 資料夾，在已啟用 `(.venv)` 的狀態下重試（如果公司 PowerShell 群組原則封鎖 `Activate.ps1`，請切換至 Windows 命令提示字元並依照步驟 3 至 5 操作）：

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (Command Prompt) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

這些套件已鎖定至經測試的版本。Foundry 整合包含預覽版 `azure-ai-inference` 相依套件。若組織套件來源找不到鎖定版本，請先確認該版本存在於公開 PyPI，再使用組織核准的來源，而不要變更版本。

### 配額、區域或模型錯誤

使用專案自己的區域。確認 `FOUNDRY_MODEL` 指定支援工具呼叫且具備配額的部署。每次重試都可能產生費用；請先找出設定原因，再重新執行步驟 5。

### 文字標點亂碼

程式會使用 UTF-8 寫入。請以 UTF-8 開啟重新導向的終端機輸出。模型輸出開始後若發生失敗，仍可能產生費用。

## 清理

此示範不會建立 Foundry 資源，因此無須在 Foundry 中刪除任何項目。請保留共用專案與模型部署。只有在您的電腦不再需要時，才移除本機的 `.venv` 或 `.env` 檔案。

## SDK 參考資料

- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/)
- [Pinned Foundry integration](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [Pinned orchestration package](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
