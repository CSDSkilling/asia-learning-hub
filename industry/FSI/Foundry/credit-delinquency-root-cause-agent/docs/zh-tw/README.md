# Credit Delinquency Root-Cause Agent

[English](../../README.md) | [繁體中文（台灣）](../zh-tw/README.md) | [简体中文](../zh-cn/README.md) | [日本語](../ja-jp/README.md) | [한국어](../ko-kr/README.md)

**從逾放高峰走向調查計畫：** 一個簡短的 Python 示範，讓三個 AI 角色在同一個 Microsoft Foundry 模型上執行，協助 Credit Risk Manager 在變更授信核准規則前判斷應檢查哪些事項。

**對象：** 向金融服務業客戶展示 Microsoft Foundry 的 MTT。**形式：** 一個命令、一份報告、沒有前端。

> **僅供示範。** 本案例中的所有公司、貸款、人物、產品、控制措施和事件均為虛構。請勿將報告用作信用決策、授信核准建議、詐欺判定或正式環境政策。

## 商業情境

Contoso Bank 是一家虛構的零售放款機構。其 Digital Unsecured Personal Loan 投資組合通常在每月撥貸批次中放款 1,000 筆合成貸款。對此教學樣本群，早期逾放是指貸款在撥貸後 90 個日曆日內，於任何時間達到至少 30 天逾期未繳（`ever_30dpd_within_90d`）。

截至 `2026-08-05` 資料截止日，下列四個批次都已完成 90 天觀察期：

| 撥貸批次 | 2026-01 | 2026-02 | 2026-03 | 2026-04 |
|---|---:|---:|---:|---:|
| 早期逾放率 | 2.00% | 2.50% | **4.80%** | 2.10% |
| 逾放筆數／撥貸筆數 | 20 / 1,000 | 25 / 1,000 | **48 / 1,000** | 21 / 1,000 |

Credit Risk Manager 知道發生了**什麼**變化，卻不知道變化的**原因**。新的 `CAMP-SPRING` 招攬活動於 `2026-03-02` 開始並持續至 4 月，`TEAM-D` 在 3 月加入，而收入驗證的 fallback 在這兩項事件發生前便已增加。本示範要回答的問題是：

> Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?

| 證據線索 | 此示範的確切觀察值 |
|---|---|
| fallback 飄移最先出現 | `stated_fallback` 在 `2026-02 H2` 達到 **16.0%**，早於 `CAMP-SPRING` 首次出現的 `2026-03-02`，也早於 `TEAM-D` 首次出現的 `2026-03-11`。 |
| 3 月組成改變 | `stated_fallback` 在 `2026-03` 達到 **38.0%**；1 月至 3 月的率／組合分解顯示，`+2.80 pp` 增幅中有 **+2.42 pp** 可歸因於 fallback 組合。 |
| 競爭說法並未同步變動 | `CAMP-SPRING` 4 月仍持續作用，但其 fallback 群組從 3 月 160 筆降至 4 月 30 筆；`TEAM-D` 也持續在 3 月 `2/120` 與 4 月 `3/160`，投資組合早期逾放率回落至 2.10%。 |

| | |
|---|---|
| **目標** | 排序可能的說法，並選擇有證據支持的檢查項目。 |
| **執行方式** | 一個 Python 命令。 |
| **取得結果** | 一份報告，包含首要假說、競爭性說法、證據缺口和後續檢查。 |

## 痛點與效益

| 痛點 | 此示範呈現的內容 |
|---|---|
| 每月總計顯示高峰，卻無法顯示機制。 | 貸款層級工具會比較收入驗證路徑、行銷活動、評分區段組合和審查流程。 |
| 多項條件幾乎同時變化。 | 比率與組合分解可區分組成變化與同組比率變化。 |
| 過去類似事件可能使團隊產生偏見。 | 兩份過往審查引導檢查方向，但不會把歷史根因當作目前證據。 |
| 有說服力的論點可能把觀察結果變成決策。 | 最終報告會說明假說、證據限制與人員責任，而不會變更政策或歸咎任何團隊。 |

## 示範的運作方式

您執行一個命令後，三個角色會依序運作，並將各自結果傳給下一個角色：

| 輸出中顯示的角色 | 工作內容 |
|---|---|
| **Data analyst** (`DataAnalysisAgent`) | 驗證並彙總全部 4,000 筆貸款資料列；計算精確的批次、驗證、行銷活動和審查團隊證據。 |
| **Past-case reviewer** (`KnowledgeAgent`) | 讀取一份相關的收入驗證審查與一份對照性的聯名卡詐欺審查，再說明各自適用或不適用的原因。 |
| **Report writer** (`ReportAgent`) | 彙整證據、排列可能說法、列出證據缺口並提出檢查建議。 |

Python 工具會計算並驗證數字，因此模型不會從原始資料列推斷數值。Microsoft Agent Framework 會將精簡的 JSON 證據套件依序從 `DataAnalysisAgent` 傳至 `KnowledgeAgent` 和 `ReportAgent`。工具輸出與兩份過往審查會傳送至 Foundry 模型，因此不會只留在您的電腦。三個角色都使用同一個既有的 Microsoft Foundry 模型部署。

此示範不會在 Foundry 中建立 agent、專案、部署、API、資料庫或前端。

## 重點摘要與講解要點

- **從偵測到調查：** 儀表板或 Copilot 審查可以顯示逾放變化。此示範會詢問變化原因，以及團隊接下來應驗證的事項。
- **工具負責計算；agent 負責解釋：** 精確的筆數與比率來自 Python。模型會將證據整理成易讀的調查內容。
- **假說，而非定論：** 報告會排序可能說法，並記錄仍缺少的資料。這些都是假說；Credit Risk Manager 負責最終判斷。
- **規模實際、內容精簡：** CSV 包含 4,000 筆合成貸款，但模型收到的是精簡的彙總證據，而非數千筆原始資料列。

## 開始示範

> **下一步：** 開啟 [SETUP.md](SETUP.md)，從頭到尾依序操作。您將登入、設定既有 Foundry 專案、執行調查並解讀報告。

您需要 Python 3.11 或更新版本、Azure CLI，以及具備支援透過 Responses API 進行工具呼叫之模型部署的 Foundry 專案（Windows PowerShell/CMD 或 macOS/Linux bash/zsh）。**模型要求會產生費用。**

## 資料與相關素材

所有記錄均為虛構。此示範使用全球性的教學情境，並未描述真實的 Contoso Bank 或任何法規門檻。

| 檔案 | 內容 |
|---|---|
| [loan_originations.csv](../../data/loan_originations.csv) | 四個月度批次共 4,000 筆合成撥貸貸款 |
| [portfolio_monthly_summary.csv](../../data/portfolio_monthly_summary.csv) | 16 筆月度資料列，涵蓋目標投資組合與三項僅供背景比較的產品 |
| [risk_monitoring_metrics.csv](../../data/risk_monitoring_metrics.csv) | 16 筆月度風險資料列，包含目標、供應商標籤和風險評級 |
| [Income-verification review](../../knowledge/review_2025_income_verification_fallback.md) | 2025 年相關案例，涵蓋驗證逾時與 fail-open 路徑 |
| [Co-brand card fraud review](../../knowledge/review_2024_cobrand_card_synthetic_id_ring.md) | 2024 年對照案例，涵蓋合成身分詐欺集團 |

**資料字典：** [DATA_DICTIONARY.md](../../DATA_DICTIONARY.md) 僅提供英文版，其中定義每個欄位、固定計數表、公用規模參考、驗證檢查與證據邊界。

## 附錄：Microsoft Learn 對應內容

**課程：** [AI-3026-A: Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/courses/ai-3026)

| Learn 模組 | 在此示範中的應用 |
|---|---|
| [Develop an AI agent with Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/) | 連線至 Foundry，並將本機驗證與文件讀取函式公開為 agent 工具 |
| [Orchestrate a multi-agent solution using Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/) | 套用[循序協調流程](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/5-use-sequential-orchestration)：分析、過往案例審查，接著製作報告 |

這是上述目標的產業延伸，不取代官方實作實驗。agent 會在本機執行，並連線至既有模型部署。
