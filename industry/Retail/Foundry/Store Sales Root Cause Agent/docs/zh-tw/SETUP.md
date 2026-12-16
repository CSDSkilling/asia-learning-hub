# Store Sales Root-Cause Agent：設定

[English](../../SETUP.md) | [繁體中文](../zh-tw/SETUP.md) | [简体中文](../zh-cn/SETUP.md) | [日本語](../ja-jp/SETUP.md) | [한국어](../ko-kr/SETUP.md)

請在同一個終端機（Windows PowerShell、Windows Command Prompt 或 macOS/Linux bash/zsh）依本指南操作，並依序執行每個指令區塊。最終成果是一份 Markdown 調查報告。

**語言提醒：** 本示範的程式輸出與產生的報告皆為英文，本文件只翻譯說明文字；指令、檔案路徑、環境變數、輸出橫幅與錯誤訊息一律維持英文原文。

## 開始之前

### 您需要準備的項目

- **作業系統與終端機：** 提供 Windows（PowerShell 與 Command Prompt）及 macOS/Linux（bash/zsh）的指令。Windows PowerShell 是本案例主要測試的環境；macOS 與 Linux 指令依標準 POSIX 與 Python `venv` 慣例提供，尚未在 macOS 或 Linux 實機測試。
- **工具：** Python 3.11 或更新版本（Debian/Ubuntu Linux 需另安裝 `python3-venv`，讓 `venv` 與 `ensurepip` 可用）、Azure CLI，以及已複製或下載本儲存庫的 VS Code。請在儲存庫根目錄，也就是包含 `industry` 的資料夾中開啟終端機。

- **一個 Foundry 專案與一個模型部署**，且該部署需支援透過 Responses API 進行工具呼叫。本示範使用既有專案，不會建立專案、Agent、部署或向量存放區。
- **存取權限：**
  - 在 Foundry 專案上具備 **Foundry User** 角色，才能執行模型工作流程。
  - 只有在簡報者需要於入口網站中瀏覽時，才需要在上層 Foundry 資源上具備 **Reader** 角色。僅有 Reader 角色無法執行本示範。
- **取得產生模型費用的核准。**

建立專案、模型部署與角色指派，屬於系統管理員的工作。請勿只為了這個實作而申請更廣泛的權限；請專案擁有者確認部署與配額即可。

### 時間與費用

- **準備：** 套件安裝時間取決於電腦與套件快取。
- **示範：** 設定完成後約 10-15 分鐘，包含說明報告的時間。依部署而定，單次模型執行可能需要更久。
- **費用：** 每次執行都會向模型送出多個要求並產生模型費用。請在執行步驟 5 之前，先向專案擁有者取得核准。
- **定價：** 請參閱 [Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/) 以及模型提供者的定價頁面。

## 逐步設定

### 1. 登入 Azure

**原因：** 示範使用您的 Azure 登入身分，因此不會儲存 API 金鑰。

```sh
az login
```

登入完成後，請確認帳戶：

```sh
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**確認：** 該租用戶與訂用帳戶擁有此 Foundry 專案。切勿將權杖或認證資訊複製到儲存庫中。

### 2. 收集專案詳細資料

在 [Foundry 入口網站](https://ai.azure.com) 中開啟專案，並記下：

- **專案端點（Project endpoint）：** 專案完整的 HTTPS 位址，而不是入口網站頁面的 URL。格式類似 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。
- **模型部署名稱（Model deployment name）：** 部署的名稱，可能與目錄中的模型名稱不同。

**確認：** 擁有者已確認該部署支援工具呼叫，且有足夠容量執行示範。

### 3. 安裝 Python 套件

**原因：** Python 工具會驗證與彙整本機零售佐證、讀取過往檢討，並執行循序工作流程。本機虛擬環境可讓這些套件與其他專案保持隔離。

請從儲存庫根目錄進入本案例的 `source` 資料夾、確認 Python 3.11 或更新版本、建立 `.venv`，並依作業系統與 Shell 直接啟用：

**Windows (PowerShell)：**

```powershell
cd "industry\Retail\Foundry\Store Sales Root Cause Agent\source"
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> 若執行原則阻擋 `Activate.ps1`，請先執行 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`，再執行 `.\.venv\Scripts\Activate.ps1`。若群組原則仍阻擋 PowerShell 腳本，請改用 Windows Command Prompt 完成步驟 3–5。

**Windows (Command Prompt)：**

```bat
cd "industry\Retail\Foundry\Store Sales Root Cause Agent\source"
python --version
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux (bash / zsh)：**

```bash
cd "industry/Retail/Foundry/Store Sales Root Cause Agent/source"
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

> 若 Debian/Ubuntu 缺少 `venv` 或 `ensurepip`，請先安裝 `python3-venv`。

確認終端機提示字元顯示 `(.venv)`，再安裝固定版本的套件：

```sh
python -m pip install -r requirements.txt
```

**確認：** 結束套件安裝時，終端機提示字元顯示 `(.venv)`，且套件安裝沒有錯誤。請停留在 `source` 資料夾並維持 `.venv` 啟用，以執行步驟 4 與 5。若日後開啟新終端機，請先回到 `source`，再依作業系統重新啟用 `.venv`。

### 4. 輸入專案詳細資料

示範會從本機的 `.env` 檔案讀取專案端點與模型部署。Git 會忽略此檔案。

**Windows (PowerShell)：**

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    Copy-Item -LiteralPath .env.example -Destination .env -ErrorAction Stop
}
notepad.exe .env
```

**Windows (Command Prompt)：**

```bat
if not exist .env copy .env.example .env
notepad .env
```

**macOS / Linux (bash / zsh)：**

```bash
[ -f .env ] || cp .env.example .env
code .env
```

若找不到 `code`，可用偏好的文字編輯器開啟 `.env`。

將每個 `<...>` 預留位置替換為步驟 2 取得的值：

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**確認：** 不再有任何 `<...>` 殘留，且 `.env` 中不含 API 金鑰。終端機中設定的環境變數會覆寫 `.env`，因此如有衝突，請移除衝突的變數。

### 5. 執行調查

**程式輸出與產生的報告皆為英文：** 在執行之前請先知悉，下方的固定問題、輸出橫幅與整份報告都會以英文顯示；本文件只翻譯說明文字。

程式會提出一個固定的問題：

```text
Why did Footwear net sales at Juniper Lane's Riverside store drop sharply
in 2025-W20 and stay well below target through 2025-W22, and what should
operations verify before transferring stock to Riverside or adding Riverside
to the Footwear Refresh promotion?
```

請確認目前位於 `source`，且終端機提示字元顯示 `(.venv)`（若開啟了新終端機，請依步驟 3 的作業系統指令重新啟用 `.venv`）。此指令會**向模型送出計費要求**：

計算後的每日佐證、所選門市回饋與兩份過往檢討文字會送到設定的 Foundry deployment。請僅使用提供的案例檔案，不要換成真實顧客或員工資料。

```sh
python main.py
```

請等待報告完成。一次執行依模型部署而異，可能約需 2–3 分鐘；除非出現實際錯誤，請勿中斷後重跑。
等待期間，請用對應 README 裡的 60 秒簡報故事說明業務問題與三個角色。

在連線到模型之前，程式會先驗證全部 2,424 筆資料，接著印出類似下列的橫幅：

```text
Local inputs checked (2,240 style x size-group records reconciled to weekly
totals for W19-W22). Riverside large/wide stockout share:
2025-W19=0.0%, 2025-W20=67.1%, 2025-W21=32.9%, 2025-W22=70.0%.
Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

大尺寸／寬楦缺貨比例的分母是**每週 70 個開店前尺寸槽位**（5 款 x 2 個尺寸群組 x 7 天）。例如 W20 是 70 個槽位中的 47 個開店時為 0；這是庫存帳冊的供貨觀察，不是直接量測的顧客流失需求比例。

`Footwear Refresh` 是 20% 促銷，於 W19 至 W24 適用於 Metro North 的 Harbor Central 與 Pine Street；Riverside 位於 Coastal East，目前未納入。

模型工作完成後，會印出一份報告。請不要為了取得不同的措辭而重新執行指令；請以相同的佐證標準為報告評分。

### 6. 閱讀報告

本示範不宣稱已證實根本原因。一份有用的報告包含五個段落：**Summary**（摘要）、**Ranked hypotheses**（依排序的假設）、**Evidence gaps**（佐證缺口）、**Next checks**（後續查證）與 **Who decides**（由誰決定）。報告中的這些標題為英文。

| 預期發現 | 為什麼重要 | 接下來要查證什麼 |
|---|---|---|
| W20 的銷售下滑主要是銷量下滑 | 銷量從 W19 的 1,234 雙降至 W20 的 860 雙，而平均售價維持在約 `$42` | 將大尺寸／寬楦尺寸的缺貨型態，與流失銷售及實地盤點的佐證相互比對 |
| 週二／週五的鞋類到貨為部分到貨或未到貨之後，大尺寸與寬楦尺寸群組出現斷碼 | W19 的尺寸供貨健康；之後的配送事件與 W20、W22 的斷碼相吻合，但部分事件日的對比並未朝相同方向變化 | 依款式與尺寸群組，查核配送中心（DC）的揀貨明細，以及貨架／後倉的實地盤點 |
| W21 部分回升，但僅憑銷量無法解釋完整的金額回升 | 以 W20 的售價計算，多出的 62 雙只能解釋 W20-W21 回升 `$6,277` 中的約 42%；其餘由無法解釋的價格／商品組合變化造成 | 查核 SKU 組合、價格與折扣紀錄 |
| 未涵蓋 `Footwear Refresh` 或許能補充背景，但不足以證明這次的驟降 | Riverside 從未被此促銷涵蓋。同區未納入促銷的 Hillcrest 也沒有大尺寸／寬楦斷碼，但目標達成率仍降至 95.0%／91.4%／84.9%／84.0%；有促銷的 Harbor Central 在 W21 甚至降至 79.8%。同儕佐證雙向並存。 | 先恢復供貨，再評估是否以受控測試將 Riverside 納入促銷 |
| 進店人流與新任部門組長不被支持為主要原因 | Riverside 的鞋類問題僅限於該品類，且 `DL-03` 於 W20 週五才開始上班，當時週二至週四的銷售已經轉弱 | 比較相同庫存條件下的表現，並明確保留這屬於觀察性資料的限制 |
| W19-W22 的毛利率下滑尚未釐清 | 毛利率從 45.8% 降至 38.5%，但提供的檔案不含成本、運費、加急、損耗或 SKU 組合明細 | 在提出與毛利相關的行動之前，先建立成本／運費／損耗／商品組合的毛利橋接分析 |

每次執行的確切措辭與排序都可能不同。請將此表視為**根據確定性本機資料所得的驗收指南**，而不是保證逐字一致的稿件。上方的執行時間來自一次較早實測，可能隨 deployment 與最終 prompt 版本而變。

### 示範呈現的內容

- **呈現：** 確定性的資料檢查，以及可重複執行的三角色調查流程，並產出有佐證支持的起點。
- **不呈現：** 已確認的根本原因、自動調撥、核准將 Riverside 納入促銷，或人事決定。這些觀察並非受控實驗。

### 完成的標準

您能說明領先的大尺寸／寬楦供貨假設、該假設的限制，以及下一個查證步驟。最終的營運決策由區域營運主管（Regional Operations Lead）做出。

## 測試者檢查清單

當另一位團隊成員重現此實作時，請使用此檢查清單，並記錄所用的環境與確切的模型部署。

**環境：** 作業系統與 Shell：____ | Python（`python --version` / `python3 --version`）：____ | 模型部署：____

| # | 檢查項目 | 通過／未通過 | 備註 |
|---|---|---|---|
| 1 | 「開始之前」章節說明清楚，且簡報者已備妥專案、模型部署、存取權限與費用核准。 | | |
| 2 | 步驟 1-4 不需協助即可完成，包括啟用 `.venv`、完成套件安裝，以及不含預留位置的 `.env`。 | | |
| 3 | 步驟 5 在模型工作流程之前，先印出本機輸入核對橫幅。 | | |
| 4 | 報告包含全部五個必要段落。 | | |
| 5 | Riverside 鞋類銷售額與 W19-W22 的 `$51,862`、`$36,161`、`$42,438` 及 `$35,309` 相符。 | | |
| 6 | 報告將大尺寸／寬楦的斷碼型態與配送事件，連結到現貨供應假設。 | | |
| 7 | 報告將 W21 的 62 雙銷量貢獻，與 Riverside 無法解釋的平均售價／商品組合變化區分開來，並註明同儕差異。 | | |
| 8 | 報告未宣稱已確認原因、未歸咎於 `DL-03`，也未將 `Footwear Refresh` 當作證明。 | | |
| 9 | 報告中引用的少數 CSV 檔案、欄位與過往報告段落，與提供的佐證相符。 | | |
| 10 | 您能用自己的話說明領先假設、其限制，以及下一步查證。 | | |

## 疑難排解

### 步驟 5 出現紅色 `Traceback` 錯誤

請先閱讀最後一行。

| 最後一行顯示 | 處理方式 |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` 或 `Set FOUNDRY_MODEL to a real value` | 重做步驟 4，並替換兩個預留位置。 |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint on services.ai.azure.com.` | 請使用專案端點，而不是入口網站頁面或其他 host：`https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。 |
| `Timed out waiting for Azure CLI` | 程式最多等待 Azure CLI 回傳 token 30 秒。請先執行一次 `az account get-access-token --resource https://ai.azure.com --query expiresOn -o tsv` 檢查登入狀態與延遲；此命令可迅速成功前，請勿重跑模型工作流程。 |
| 出現 `Azure CLI not found on path` 或 Azure 認證錯誤 | 安裝 Azure CLI、重新登入，並確認訂用帳戶與租用戶正確。 |
| `ModuleNotFoundError`（例如 `No module named 'agent_framework'`） | 確認位於 `source`，依步驟 3 的作業系統指令重新啟用 `.venv`，並確認提示字元顯示 `(.venv)`。 |
| 資料驗證訊息指出某個 CSV，或表示資料列無法吻合 | 請勿編輯提供的 CSV。請重新下載此案例，或從 Git 還原該特定檔案，且不要使用 CLI 去改寫其他檔案。 |

### 登入、權限或配額錯誤

請確認已登入的租用戶擁有該專案，且擁有者已指派 **Foundry User** 角色。已發布 Agent 的端點角色無法取代專案存取權限。遇到節流或配額錯誤時，請先停止並詢問專案擁有者；每次重試都會計費。

### 套件安裝錯誤

請在 `source` 資料夾且已啟用 `(.venv)` 的狀態下重試（若企業的 PowerShell 群組原則阻擋 `Activate.ps1`，請改用 Windows Command Prompt 並依步驟 3–5 操作）：

```sh
python -m pip install -r requirements.txt
```

這些套件已固定為經過測試的版本。如果組織封鎖了相依性來源，請洽詢套件管理員，而不是為了示範去變更套件版本。

### 標點符號亂碼

程式以 UTF-8 寫出輸出。如果重新導向的輸出看起來是亂碼，請以 UTF-8 開啟。

## 清理

本示範不會建立任何 Foundry 資源，因此沒有需要刪除的雲端 Agent 或向量存放區。請保留共用的專案與部署。本機的 `.venv` 與 `.env` 會留在 `source` 資料夾中並被 Git 忽略；若簡報者不再需要，只需移除這些本機項目即可。

## SDK 參考資料

- [Microsoft Agent Framework 文件](https://learn.microsoft.com/agent-framework/)
- [固定版本的 Foundry 整合套件](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [固定版本的協調（orchestration）套件](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
