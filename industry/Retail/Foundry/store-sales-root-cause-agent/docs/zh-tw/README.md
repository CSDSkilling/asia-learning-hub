# Store Sales Root-Cause Agent（門市銷售根本原因分析 Agent）

[English](../../README.md) | [繁體中文](../zh-tw/README.md) | [简体中文](../zh-cn/README.md) | [日本語](../ja-jp/README.md) | [한국어](../ko-kr/README.md)

**從銷售下滑到調查計畫：** 這是一個簡短的 Python 示範，由三個執行於 Microsoft Foundry 模型上的 AI 角色，協助 Juniper Lane 區域營運主管（Regional Operations Lead）了解 Riverside 門市鞋類（Footwear）銷售為何急遽下滑。

**適用對象：** 向零售客戶介紹 Microsoft Foundry 的 MTT。 **形式：** 一個指令、一份報告、無前端介面。 **示範時間：** 設定完成後 10-15 分鐘。

## 業務情境

Juniper Lane 既有的 [Weekly Store Performance & Promotion Review](../../../../Copilot/Weekly%20Store%20Performance%20%26%20Promotion%20Review/README.md) 已經呈現**發生了什麼事**。在 2025-W19 至 2025-W22 期間，Riverside 鞋類銷售在 W20 急遽下滑，並持續低於每週 `$54,000` 的目標：

| 報告週別 | 鞋類淨銷售額 | 目標達成率 |
|---|---:|---:|
| 2025-W19 | `$51,862` | 96.0% |
| 2025-W20 | **`$36,161`** | **67.0%** |
| 2025-W21 | **`$42,438`** | **78.6%** |
| 2025-W22 | **`$35,309`** | **65.4%** |

Riverside 門市在 W22 的回饋指出，顧客詢問較寬的尺寸，且有好幾位顧客因為找不到 size 11 而離開。區域營運主管現在手上有先前 Copilot 檢視所缺少的每日庫存與門市營運明細檔案。

`Footwear Refresh` 是 20% 促銷，W19 至 W24 僅適用於 Metro North 的 Harbor Central 與 Pine Street。Riverside 位於 Coastal East，目前未納入。

決策問題如下：

> 為什麼 Riverside 門市的鞋類淨銷售額在 2025-W20 急遽下滑，直到 2025-W22 仍遠低於目標？在將庫存調撥至 Riverside，或將 Riverside 納入 `Footwear Refresh` 促銷之前，營運團隊應該先查證什麼？

| | |
|---|---|
| **目標** | 對可能的解釋排序，並選出接下來要做的查證。 |
| **您要執行** | 一個 Python 指令。 |
| **您會得到** | 一份報告，包含佐證、未知事項，以及可直接據以行動的查證清單。 |

## 60 秒簡報故事

> 「Riverside 的鞋類銷售在一週內從約 $52,000 掉到 $36,000。`Footwear Refresh` 目前只涵蓋 Metro North，不包含 Riverside。在團隊決定調撥庫存至 Riverside，或將門市納入這項 20% 促銷之前，區域營運主管想知道原因。這個示範把一個固定的問題交給三個角色處理：資料分析師對照每週報表，驗證 2,240 筆每日款式與尺寸群組紀錄；過往案例檢閱者查閱兩份先前的門市檢討；報告撰寫者則對各種解釋排序，並列出仍然缺少的資訊。重點不是讓 AI 直接宣告成因，而是把龐大且可追溯的資料集，轉化為更精簡、更完善的調查計畫。」

## 痛點與效益

| 痛點 | 示範呈現的內容 |
|---|---|
| 每週總計只能看出下滑，卻看不出是否由現貨供應不足所造成 | 對照連續的庫存帳冊，檢查各款式與尺寸群組的每日庫存 |
| 門市的一則意見容易被誤當成證據 | 將結構化資料與門市回饋視為不同性質的佐證 |
| 銷售回升容易被歸功於某一個明顯的變動 | 將 W21 的銷量回升，與無法解釋的售價與商品組合變化區分開來 |
| 相似的過往案例容易主導討論 | 過往檢討用來引導查證方向，但不作為當前成因的證明 |

## 示範運作方式

一個指令先檢查本機檔案，接著由三個角色依序運作：

| 角色（程式碼中顯示的名稱） | 負責的工作 |
|---|---|
| **資料分析師**（`DataAnalysisAgent`） | 將 2,240 筆每日紀錄與每週報表對帳，檢查大尺寸與寬楦尺寸的現貨供應，並比對進店人流、到貨狀況與鞋類部門組長的排班 |
| **過往案例檢閱者**（`KnowledgeAgent`） | 讀取一份相關的尺寸配貨檢討，以及一份不相符的促銷陳列檢討 |
| **報告撰寫者**（`ReportAgent`） | 對各種解釋排序、點出佐證缺口，並提出接下來的查證項目 |

檔案驗證與計算由 Python 工具負責。Microsoft Agent Framework 會將這些佐證依序傳遞給三個角色，並由一個既有的 Microsoft Foundry 模型部署撰寫最終的調查報告。本示範不會建立任何 Foundry Agent 或部署，只會呼叫既有的模型。

## 為什麼選用 Foundry 與 Agent Framework

把 CSV 貼進聊天視窗，適合臨時性的探索。本實作示範的是針對較大型零售資料集、可重複執行的 Agent 工作流程：

- 在任何模型要求送出之前，Python 會先驗證 2,424 筆資料。
- 每日銷量與銷售額必須與每週報表中的 16 筆鞋類資料完全吻合。
- 每個角色只負責一項工作，報告取得的是有依據的計算結果，以及相關的過往案例。
- 透過 Microsoft Entra 登入既有的 Foundry 專案；示範中不儲存任何 API 金鑰。

這是一個開發人員實作（developer lab），不是入口網站 Agent 或僅靠提示詞上傳檔案的示範。若學習目標是建立對話式知識 Agent，請使用 Agent Builder 或 Copilot Studio；若目標是以確定性的本機工具進行可重複的多 Agent 調查，則使用本案例。

## 資料

前三份 CSV 是 Copilot 情境中未經修改的副本。每日資料檔則是新增的合成資料。全部 2,424 筆資料皆為虛構。

| 檔案 | 筆數 | 內容 |
|---|---:|---|
| [store_weekly_sales.csv](../../data/store_weekly_sales.csv) | 64 | 四間門市的每週銷售額、目標、銷量、毛利率與促銷標記 |
| [promo_calendar.csv](../../data/promo_calendar.csv) | 3 | 鞋類、服飾與廚房用品的促銷期間 |
| [store_feedback.csv](../../data/store_feedback.csv) | 5 | 門市意見，包括 Riverside 在 W22 提出的尺寸供貨回饋 |
| [footwear_daily_inventory_sales.csv](../../data/footwear_daily_inventory_sales.csv) | 2,240 | 五個款式、四個尺寸群組的每日庫存、到貨、銷量與淨銷售額 |
| [store_daily_ops.csv](../../data/store_daily_ops.csv) | 112 | 每日鞋類配送車狀態、進店人流與鞋類部門組長 |

新增的每日庫存資料，依每間門市、每個款式、每個尺寸群組各自遵循一條連續的帳冊。週二／週五的補貨、現貨供應、銷量與淨銷售額彼此連動，而不是各自獨立產生的彙總數字。主力尺寸與大尺寸／寬楦的需求被刻意設計得夠真實、值得調查，但這些紀錄仍是合成的教學資料。

標題中的缺貨比例是以**每週 70 個大尺寸／寬楦開店槽位**衡量：5 個款式 × 2 個尺寸群組 × 7 天。例如 Riverside W20 是 70 個槽位中的 47 個開店時為 0。這表示帳冊內的尺寸供應斷裂，不等於已直接量測顧客流失需求。

例如，以下是 Riverside 在 W20 每天一筆的 `FW-101 / Wide (10W-12W)` 資料，是 2,240 筆帳冊中一小段適合簡報者說明的切片：

| 日期 | 期初庫存（雙） | 到貨（雙） | 售出（雙） | 鞋類配送車 |
|---|---:|---:|---:|---|
| 2025-05-12 | 10 | 0 | 8 | 無預定配送 |
| 2025-05-13 | 13 | 11 | 9 | 部分到貨 |
| 2025-05-14 | 4 | 0 | 4 | 無預定配送 |
| 2025-05-15 | 0 | 0 | 0 | 無預定配送 |
| 2025-05-16 | 0 | 0 | 0 | 未到貨 |
| 2025-05-17 | 0 | 0 | 0 | 無預定配送 |
| 2025-05-18 | 0 | 0 | 0 | 無預定配送 |

欄位定義、白話名詞對照、驗證規則與佐證界線，請參閱 [DATA_DICTIONARY.md](../../DATA_DICTIONARY.md)（英文，為技術參考的唯一來源）。報告也會讀取[尺寸配貨先例](../../knowledge/review_2024_size_curve_allocation.md)與[促銷陳列反例](../../knowledge/review_2024_promo_display_mismatch.md)。

## 零售術語對照（簡報者專用）

下表整理資料與報告中的主要用語。程式輸出與產生的報告皆為英文；向客戶說明時，可使用中間欄的繁體中文零售常用說法。

| 英文用語 | 繁體中文用語 | 在本示範中的意思 |
|---|---|---|
| broken size run | 斷碼 | 某款式的部分尺寸庫存為零；即使其他尺寸仍有貨，顧客也買不到自己的尺寸 |
| wide fit | 寬楦 | 楦型較寬的鞋款；對應本示範的尺寸群組 `Wide (10W-12W)` |
| replenishment | 補貨 | 鞋類補貨依固定排程，只在週二與週五到貨 |
| foot traffic | 進店人流（來客數） | 門口計數器每日記錄的整間門市進店人次 |
| gross margin | 毛利率 | 每週資料提供的毛利百分比；不含成本、運費、損耗與商品組合的明細 |
| average selling price | 平均售價 | 鞋類淨銷售額除以售出雙數；會隨價格、折扣或商品組合而變動 |
| Footwear department lead | 鞋類部門組長 | 該門市當日負責鞋類部門的當班人員（例如 `DL-03`） |
| hypothesis | 假設 | 根據資料與過往案例提出、尚待查證的可能解釋，不是已證實的原因 |

> **尺寸換算提醒：** `US 11 約 29 cm`，僅供簡報說明的概略對照；實際換算會因品牌而異，請以品牌尺寸表為準。

## 有用的結果長什麼樣子

確切的文字敘述可能不同，但一份完整的報告應該：

- 呈現 Riverside 四週的銷售結果，以及 W20-W22 未達目標的情形；
- 以 70 個槽位中的缺貨分子、配送事件、每 1,000 名進店顧客售出雙數，以及反例（例如配送未到卻仍有銷售）評估 `US 11-12` 與 `Wide (10W-12W)` 的斷碼假設；
- 說明多出的 62 雙可支持 W21 回升在銷量面的表現，而金額回升的一部分仍屬價格或商品組合的疑問；
- 將缺少促銷涵蓋視為有用的背景，而非已證實的成因；
- 比較 Hillcrest 與 Metro North 同儕，呈現支持與反駁促銷假設的雙向佐證；
- 不歸咎於新任部門組長（`DL-03`），也不假設穩定的門口人流就代表需求沒有改變；
- 指出缺少的流失銷售、實地盤點、配送中心（DC）出貨明細，以及成本／運費／損耗／商品組合佐證；
- 建議在將庫存調撥至 Riverside 或將 Riverside 納入促銷之前先進行查證，並在結尾劃清由人做最終決策的界線。

## 開始示範

請依照 [SETUP.md](SETUP.md#開始之前) 中的六個步驟操作。

您需要 Python 3.11 或更新版本、Azure CLI，以及一個已有模型部署的既有 Foundry 專案（Windows PowerShell/CMD 或 macOS/Linux bash/zsh）。**模型要求會產生費用。** 示範程式的輸出與產生的報告皆為英文，詳見 SETUP.md 第 5 步。

## 重點整理與說明要點

- **從偵測到調查：** Copilot 案例呈現發生了什麼事；這個 Foundry 案例則追問為什麼，以及接下來該查證什麼。
- **工具負責計算，Agent 負責說明：** 2,240 筆帳冊與每週的精確對帳都由 Python 驗證；模型則把佐證整理成易讀的調查報告。
- **是假設，不是定論：** 由區域營運主管決定營運上的因應作法。本示範絕不會變更庫存、下單補貨、設定促銷，或歸咎於任何員工。

## 附錄：Microsoft Learn 對應

**課程：** [AI-3026-A: Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/courses/ai-3026)

| Learn 模組 | 在本示範中的應用 |
|---|---|
| [Develop an AI agent with Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/) | 連線到 Foundry，並將本機的零售分析與文件讀取函式公開為 Agent 工具 |
| [Orchestrate a multi-agent solution using Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/) | 套用循序協調（sequential orchestration）：資料分析、過往案例檢閱，再以共用佐證撰寫報告 |

這是將上述學習目標延伸到特定產業的應用，並非取代官方實作練習。Agent 角色在本機執行，並呼叫既有的模型部署。
