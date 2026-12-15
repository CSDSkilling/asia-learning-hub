**語言：** [English (Primary)](../../lab.md) · [简体中文](../zh-CN/lab.md) · **繁體中文** · [日本語](../ja/lab.md) · [한국어](../ko/lab.md)

[概覽](./README.md) · **實驗手冊** · [提示語包](./prompt-pack.md) · [講師指南](./instructor-guide.md)

# 漸進式 Excel Copilot 財務稽核實驗

| 實驗資訊 | 內容 |
| --- | --- |
| 時長 | 主線 **60 分鐘** |
| 主要活頁簿 | [下載 04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx) — 階段 1–6 都使用此份**單一活頁簿** |
| 對象 | 負責引導實作財務與稽核示範的 MTT |
| 訓練授權 | 虛構示範資料；僅供訓練使用 |

> [!WARNING]
> 本實驗中的所有組織、人員、交易與結論均為虛構。請將這些檔案用於示範推理，而非做出實際的稽核、稅務或財務決策。

## 準備

1. 下載並將 [04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx) 上傳至 **OneDrive**，再於 Excel 網頁版中開啟，並啟用 **Allow editing** 與 **AutoSave**。
2. **在階段 6 前都保持 `Trainer_Answer_Key` 關閉。** 主線作業全程都在此活頁簿內完成。
3. 使用 **7 段式提示語公式**：`扮演 [角色]。使用 /[檔案] [執行任務]。聚焦於 [重要事項]。提供 [格式]。保持 [長度／語氣／對象]。說明每個重點的來源。`
4. 持續套用**三項習慣**：**檢查工作表 · 將每項主張追溯至來源 · 呈現前先驗證**。

> [!NOTE]
> [05_Corporate_Tax_Computation.xlsx](../../data-files/05_Corporate_Tax_Computation.xlsx) **直到選修延伸 C 才需要**。主線期間請勿開啟。

## 階段 1 — 瞭解活頁簿

**示範／暖身 · `General_Ledger`**

```text
請為新任稽核團隊成員將 General_Ledger 表格摘要成 5 個重點：日期範圍、資料列總數、依 Source 與 Entity 的分布，以及負數金額或文字時間戳記等資料異常。
```

**追問**

```text
這個表格中的哪些欄位有助於找出異常的 Manual 分錄；活頁簿中哪些其他工作表含有參考資料？請勿開啟或讀取 Trainer_Answer_Key。
```

<details>
<summary><strong>檢查範例 — 階段 1 真實情況</strong></summary>

- **3,600** 筆依時間排序的資料列，期間為 **2026-01-01** 至 **2026-12-31**。
- **Source：** `POS` **1,510**；`E-commerce` **1,000**；`ERP` **770**；`Manual` **320**。
- **Entity：** `SG` **1,607**（`SGD`）；`MY` **1,133**（`MYR`）；`TH` **860**（`THB`）。
- `Local Amount` 已換算為 `SGD`，其中 **2,256** 筆為正數、**1,344** 筆為負數；範圍為 **-1,250,000 至 450,000**。
- `Posting Time` 以文字儲存，範圍為 **08:00 至 23:48**。
- 資料異常：**2,345** 筆的 `Vendor ID` 空白；**427** 筆的 `Document Date` 早於 `Posting Date`；**1** 筆為 `Reversal = Yes`（`JRN-003600`）。
- 參考工作表：`Chart_of_Accounts`（**15**）、`Vendors`（**25**）、`Employees`（**16**）、`Expenses`（**450**）、`Budget_vs_Actual`（**12 months**）及 `Audit_Findings`（**空白輸出**）。

</details>

## 階段 2 — 基本編輯：醒目標示、篩選與排序

**示範／暖身 · `General_Ledger`**

```text
請將 Local Amount 大於 50,000 或小於 -50,000 的儲存格，以淺紅色填滿及深紅色文字醒目標示。
```

**追問**

```text
請篩選表格，只顯示 Source = Manual，並依 Local Amount 從大到小排序。接著列出前 3 筆正數 Manual 分錄，以及金額最小的 Manual 分錄。
```

<details>
<summary><strong>檢查範例 — 階段 2 真實情況</strong></summary>

- 此規則共醒目標示 **14 筆資料列：11 筆正數＋3 筆負數**。既有的 **N 欄資料橫條（Data Bars）保持不變**。
- 正當的大額範例包括 `JRN-003060`（**SGD 112,640.50**、`renovation`）、`JRN-001799`（**SGD 94,320.85**、`stock receipt`）、`JRN-002963`（**-84,250.30**、`11.11 sales`）及 `JRN-003158`（**-68,420.55**、`Black Friday`）。
- 主要異常包括 `JRN-003574`（**450,000**）、`JRN-003364` 與 `JRN-003365`（各 **100,000**）、`JRN-003514`（**99,900**）、`JRN-002551`（**86,100**）及 `JRN-003600`（**-1,250,000**）。
- 保留**小於 -50,000** 分支很重要；否則規則會漏掉 `JRN-003600`。
- `Source = Manual` 會傳回 **320 筆資料列**。由大到小排序後，前三筆正數為 `JRN-003574`（**450,000**）、`JRN-003364`（**100,000**）及 `JRN-003365`（**100,000**）。最負的項目是 `JRN-003600`（**-1,250,000**）。

</details>

> [!IMPORTANT]
> 階段 2 結束時，請選取**清除所有篩選條件**，並在進入階段 3 前將 `Journal ID` 還原為 **A→Z**。

## 階段 3 — 公式旗標與公式解說

**實作 · `General_Ledger`**

```text
新增名為 Self_Approved 的欄位，當 Prepared By 等於 Approved By 時顯示 Yes；並新增名為 Late_Posting 的欄位，當 Posting Time 晚於 20:00 時顯示 Yes。
```

**追問 1**

```text
有多少筆 Manual 分錄同時符合 Self_Approved = Yes 與 Late_Posting = Yes？請列出其 Journal ID、Description 與 Local Amount。
```

**追問 2**

```text
請逐步解釋 Late_Posting 欄位的公式，並驗證當 Posting Time 的文字值等於 20:00（例如 JRN-001658）時的傳回值。
```

<details>
<summary><strong>檢查範例 — 階段 3 真實情況</strong></summary>

- `Self_Approved = Yes`：**2 筆資料列** — `JRN-003005`（`E007`、**SGD 18,420**、`10:05`）及 `JRN-003514`（`E001`、**SGD 99,900**、`22:55`）。
- `Late_Posting = Yes`（`> 20:00`）：所有來源合計 **165 筆資料列**，其中包含 **51 筆 Manual**。
- Manual ＋自行核准＋晚間過帳：**1 筆資料列** — `JRN-003514`、`Expedited year-end cross-border distribution charter - Inv MEL-261231`、**SGD 99,900**。
- 精確的 `20:00` 邊界案例必須傳回 **No**：`JRN-001658`（Manual）、`JRN-000974`（POS）及 `JRN-002152`（E-commerce）。

若文字時間比較結果不正常，請在表格中使用此備援公式：`=IF(TIMEVALUE([@[Posting Time]])>TIME(20,0,0),"Yes","No")`。

</details>

> [!IMPORTANT]
> 每次檢查之間，以及進入階段 4 前，請**清除所有篩選條件**。

## 階段 4 — 視覺化型態：樞紐分析表與圖表

**實作 · `General_Ledger` → 新工作表**

```text
請從 GeneralLedgerTable 在新工作表建立樞紐分析表，將 Posting Date 依 Month 分組作為列、Source 作為欄，並同時以 Count of Journal ID 與 Sum of Local Amount 作為值。
```

**追問**

```text
請建立圖表顯示每月 Manual 分錄的 Count of Journal ID，並說明樞紐分析表中哪個月最突出。
```

<details>
<summary><strong>檢查範例 — 階段 4 真實情況</strong></summary>

樞紐分析表涵蓋 **3,600 筆資料列**，`Sum of Local Amount` 的淨額為 **SGD 5,706,104.51**。

| Source | Net Local Amount (SGD) |
| --- | ---: |
| ERP | 4,556,828.47 |
| Manual | 632,797.87 |
| POS | 402,629.61 |
| E-commerce | 113,848.56 |

**12 月明顯突出：**

- 共有 **410** 筆分錄，其中包含 **58 筆 Manual 分錄** — 是 1 月至 11 月每月 **22–25 筆 Manual 分錄**的兩倍以上。
- 12 月是**唯一 Manual 淨額為負數的月份**，為 **-211,052.53**；1 月至 11 月則為 **+14,050.83 至 +205,729.04**。
- 這使所有來源的 12 月淨額降至全年最低，為 **+239,890.55**。
- 稽核提示：全年 Manual 淨額 **SGD 632,797.87** 掩蓋了 **SGD 4,064,780.99** 的絕對金額總量（超過淨額的 6 倍），因為 `-1,250,000` 抵銷了大型借方。
- 選修比較：`Budget_vs_Actual` 工作表顯示 FY2026 實際營收 **SGD 151.8M** 與實際營業費用 **SGD 39.6M**，並附有預先建立的每月 **Revenue Budget vs Actual** 圖表。

</details>

## 階段 5 — 找出例外項目並檢查供應商

**實作 · 回到 `General_Ledger` ＋ `Vendors`**

1. 回到 **`General_Ledger`**，並在 **`GeneralLedgerTable`** 內按一下。

```text
請找出看似異常的分錄：在同一 Posting Date 將相同金額過帳至同一 Vendor ID、略低於 SGD 25,000 的金額，以及 12 月金額為 SGD 1,000 整數倍（含負數）的 Manual 分錄。說明每項為何異常。
```

**追問**

```text
請在 Vendors 工作表中查詢每個 Vendor ID，並將連結至 Status = Dormant 或 Related Party = Yes 的供應商的分錄加上旗標。
```

<details>
<summary><strong>檢查範例 — 階段 5 真實情況</strong></summary>

- **同一供應商、同一天、同一金額：** `JRN-003364` 與 `JRN-003365` 各為 **SGD 100,000**，受款供應商為 `V0007 Harbour Legal`，日期為 **2026-12-15**（**合計 200,000**），時間分別為 `23:01` 與 `23:03`。也請檢查 **2026-12-28** 過帳至 `V0001`、金額各為 **SGD 24,950** 的 `JRN-003533`–`JRN-003535`。
- **略低於 SGD 25,000：** `JRN-003533` 至 `JRN-003535` 是 **2026-12-28** 過帳至 `V0001 Pacific Freight Solutions` 的三筆晚間分錄，每筆 **24,950**，在 `21:10` 至 `21:14` 之間合計 **SGD 74,850**。請比較一次性且屬正常例行 ERP 發票的 `JRN-001198`：日期 **2026-05-14**、供應商 `V0019`、金額 **SGD 24,485.60**。單獨一筆低於門檻的金額，本身不代表拆單付款型態。
- **12 月金額為 SGD 1,000 整數倍（含負數）的 Manual 分錄：** 58 筆中有 **4 筆** — `JRN-003364` **100,000**、`JRN-003365` **100,000**、`JRN-003574` **450,000** 及 `JRN-003600` **-1,250,000**。
- **供應商檢查：** `V0005 Meridian Executive Logistics` 的 `Related Party = Yes`，共有 **11 筆資料列**：10 筆低於 **25K** 的例行 ERP 發票，加上 **1 筆高於 25K 的異常**，即 **SGD 99,900** 的 `JRN-003514`。
- `V0006 OldTech Supplies` 的 `Status = Dormant`，共有 **3 筆資料列**：1 月／2 月兩筆低於 **3.5K** 的小額舊帳結清項目，加上 **1 筆高於 25K 的異常**，即 **SGD 450,000** 的 `JRN-003574`。

> 若 Copilot 遺漏資料列，請使用 `XLOOKUP` 針對 `VendorsTable` 的 `Vendor ID` 驗證 `Status` 與 `Related Party`。

</details>

## 階段 6 — 排列前 5 名並複核

**實作 · `General_Ledger` → `Audit_Findings` → `Trainer_Answer_Key`**

```text
請依優先順序摘要前 5 個例外項目，包含 Journal ID、金額、異常原因，以及我們應要求補充的佐證。
```

將已驗證的前 5 名複製到 `Audit_Findings`，再開啟 `Trainer_Answer_Key` 比較，並說明差異。

<details>
<summary><strong>前 5 名解答鍵</strong></summary>

| 優先順序 | Journal ID | Exposure (SGD) | 名列清單首位的原因 | 首先應要求的佐證 |
| ---: | --- | ---: | --- | --- |
| 1 | `JRN-003600` | 1,250,000 | 金額最負的貸項沖銷（`Local Amount` `-1,250,000`） | 沖銷依據、核准軌跡與來源過帳 |
| 2 | `JRN-003574` | 450,000 | 連結至 dormant 供應商（`V0006`）的大額 Manual 分錄 | 合約、發票、付款證明、核准及供應商重新啟用紀錄 |
| 3 | `JRN-003364 / JRN-003365` | 200,000 | 同一天過帳至 `V0007`、看似重複的一組分錄 | 兩張發票、服務佐證、付款狀態及重複檢查 |
| 4 | `JRN-003514` | 99,900 | 連結至 Related Party（`V0005`）的晚間過帳且自行核准 Manual 分錄 | 關係人核准、合約、定價佐證及付款證明 |
| 5 | `JRN-003533 to JRN-003535` | 74,850 | 三筆略低於 SGD 25,000、同一供應商的 Manual 分錄 | 採購訂單、發票、合併核准及付款證明 |

_註：`Exposure (SGD)` 顯示絕對曝險金額（與 `Trainer_Answer_Key` 一致），而 `General_Ledger!N3604` 將 `JRN-003600` 儲存為有號貸項 `-1,250,000`。_

`Trainer_Answer_Key` 也列出在**選修延伸 A：Python in Excel** 發現的 `JRN-002551`，以及在**選修延伸 B：Expenses** 發現的 `EXP-00383 / EXP-00384`。

</details>

### 六個複核問題

| 面向 | 呈現前應詢問的問題 |
| --- | --- |
| **Source** | 哪一份活頁簿、工作表、表格或資料列支持此項觀點？ |
| **Evidence** | 哪些獨立佐證可以確認或質疑此項觀點？ |
| **Status** | 已驗證、屬工作中例外項目，還是尚未測試？ |
| **Audience** | 誰需要此項發現，以及需要何種詳細程度？ |
| **Action** | 接下來應向誰要求什麼，期限為何？ |
| **Professional boundary** | 此結論是否在資料範圍內，還是隱含我們不具資格提出的意見？ |

### 今日所學

| 階段 | 實務成果 |
| --- | --- |
| 1 | 摘要活頁簿並熟悉其來源工作表。 |
| 2 | 在不破壞既有格式的情況下醒目標示、篩選與排序。 |
| 3 | 新增公式旗標並測試邊界案例。 |
| 4 | 使用樞紐分析表與圖表視覺化每月型態。 |
| 5 | 分析例外型態，並補入供應商狀態。 |
| 6 | 排列發現優先順序、記錄證據需求並複核差異。 |

---

> [!NOTE]
> **選修延伸 — 時間不足時可略過。** 每項延伸皆為獨立內容。

## 選修延伸 A — 使用 Python in Excel 進行進階分析

使用同一份 [04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx) 活頁簿及 `General_Ledger` 工作表。

> [!WARNING]
> 此延伸需要**已啟用 Python 的 Excel Copilot**。**Formulas → Insert Python** 會開啟 Python 程式碼編輯器，而非自然語言提示語。如果 Copilot 尚未啟用 Python，請略過此延伸。

```text
在 Excel 中使用 Python 對 GeneralLedgerTable 進行分析：依小時與 Source 分析 Posting Time（繪製圖表），並檢查每種 Currency 的 FX Rate 一致性，以標記任何離群值。
```

<details>
<summary><strong>檢查範例 — 選修延伸 A 真實情況</strong></summary>

- **21:00–23:59 有 7 筆資料列，均為 100% Manual：** `JRN-003364`、`JRN-003365`、`JRN-003514`、`JRN-003533`、`JRN-003534`、`JRN-003535` 及 `JRN-003600`。
- FX 一致性：`SGD = 1.000`（**1,607 筆資料列**）、`MYR = 0.310`（**1,133 筆資料列**）及 `THB = 0.039`（**860 筆中的 859 筆資料列**）。
- 一筆離群值：**2026-09-30** 的 `JRN-002551`，Manual，**THB 2,100,000 × 0.041 = SGD 86,100**；若使用 `0.039` 則為 **SGD 81,900**，差額為 **SGD 4,200**。

</details>

## 選修延伸 B — Expenses 重複項目

使用同一份 [04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx) 活頁簿及 `Expenses` 工作表。

```text
請在 ExpensesTable 中找出重複申報，以及 Approver 等於 Employee ID 的申報（自行核准旗標）。
```

<details>
<summary><strong>檢查範例 — 選修延伸 B 真實情況</strong></summary>

- **450** 筆多幣別申報：`SGD` **285**、`THB` **88** 及 `MYR` **77**。
- 狀態：`Paid` **344**、`Approved` **67** 及 `Submitted` **39**。
- **28** 筆無收據，**18** 筆觸發自行核准旗標（`Approver = Employee ID`；其中 **3** 筆 — 包括 `EXP-00383` — 仍為 `Submitted`，而非已完成核准）。
- **1 組重複項目：** `EXP-00383`（`Receipt = No`、自行核准旗標 `E007`、`Submitted`）及 `EXP-00384`（`Receipt = Yes`、核准人 `E001`、`Approved`）。兩筆日期皆為 **2026-11-15**，員工為 `E007`，供應商為 `V0008`，金額皆為 **SGD 18,420**，且為與 `JRN-003005` 相同的飯店活動。

> [!IMPORTANT]
> 請將此組費用申報與 `JRN-003005` 視為同一項關聯的飯店活動；不要在前五名總額中重複計算該項問題。

</details>

## 選修延伸 C — 公司稅複核（第二份活頁簿）

活頁簿 `04_Audit_Analytics.xlsx` 的主線已完成。將 [05_Corporate_Tax_Computation.xlsx](../../data-files/05_Corporate_Tax_Computation.xlsx) 上傳並於 **OneDrive** 中開啟，並啟用 **Allow editing** 與 **AutoSave**。

> [!WARNING]
> 此活頁簿使用虛構、簡化的訓練假設。其內容**不是稅務建議**，且任何結論都不應呈現為稅務意見。

### 提示語 1 — `Tax_Adjustments`

```text
請以資深稽核員身分，在 Tax_Adjustments 工作表中列出 Evidence Status 不是 Provided 的項目、仍需的佐證，以及各項所在的資料列。請註明這些是訓練假設，而非稅務意見。
```

<details>
<summary><strong>檢查範例 — 缺少佐證的項目</strong></summary>

**10 項調整中的 5 項**缺少 `Provided` 佐證。保留 Copilot 傳回的工作表資料列參照：

- `CA`：`Draft only`，**-980,000**。
- `ENT`：`Incomplete`，**+155,000**。
- `RPF`：`Missing`，調整 **0**，會計金額 **640,000**。
- `PROV`：`Incomplete`，**+440,000**。
- `RD`：`Incomplete`，**-300,000**。

</details>

### 手動追溯 — `Tax_Computation`（無提示語）

手動追溯活頁簿計算：

`5,500,000` PBT ＋ `-145,000` 淨調整 ＝ `5,355,000` × `17%` ＝ `910,350` − `75,000` 訓練稅額抵減 ＝ **`835,350`**（有效稅率 **`15.19%`**）。

> [!NOTE]
> `Assumptions` 所示的捐贈倍數 `2.5` 與 CA 稅率 `20%`，在此訓練活頁簿的公式中**並未套用**。

### 提示語 2 — `Review_Summary`

```text
請以資深稽核員身分，在 Review_Summary 中為每個領域草擬結論與後續行動，並具名指出仍需的佐證。不提供稅務意見：這些是訓練假設。
```

<details>
<summary><strong>檢查範例 — 複核結論</strong></summary>

- `Review_Summary` 具有 **4 個預建領域**；請為每個領域提供結論、後續行動，以及具名列出仍需的佐證。
- 結論應保持事實導向，並維持在虛構活頁簿假設的範圍內。
- 此活頁簿中的 **640,000 關係人費用**，與 `04_Audit_Analytics.xlsx` 的 **99,900** 金額互不相關；請勿合併或替代。

</details>
