**語言：** [English (Primary)](../../README.md) · [简体中文](../zh-CN/README.md) · **繁體中文** · [日本語](../ja/README.md) · [한국어](../ko/README.md)

# Excel 中的 Microsoft 365 Copilot — 漸進式財務與稽核示範

> [!WARNING]
> 本套件使用 Meridian Retail Group Pte. Ltd. 的虛構訓練資料。Copilot 提出建議，團隊負責驗證。本內容不是稽核、稅務或授信建議。

## 情境

一個 FSI 授信、財務與稽核團隊正在檢視借款人 **Meridian Retail Group Pte. Ltd.**，該集團在 SG/MY/TH 擁有 18 間門市、1 個電子商務平台與 3 個配送中心（DCs）。截至 2026 年 12 月 31 日的 FY2026，該集團申報：

- 營收 SGD 151.8M，成長 20.1%；毛利 SGD 45.1M，成長 15.1%。
- 營業費用 SGD 39.6M，成長 25.7%；PBT SGD 5.5M，下降 28.6%。
- 存貨 SGD 29.7M，成長 42.8%；應收帳款 SGD 13.9M，成長 67.5%。
- 董事會期限為 2027 年 2 月 20 日，屆時需說明績效惡化原因並界定複核優先順序。

本套件使用一份**擬真且內容擴充的單一活頁簿資料集**：3,600 筆依時間排序的 GL 分錄、450 筆多幣別費用申報、25 家區域供應商與 16 名員工。異常項目自然埋藏在 9 月、11 月與 12 月，並使用真實但不透露答案的會計說明。課程沿著從初學者導覽到 Excel 中的 Copilot 進階分析逐步推進，過程無須更換活頁簿。

## 痛點

- 從數千筆交易抽樣時，可能漏掉橫跨不同會計科目、月份與幣別的型態。
- 在 3,600+ 資料列中，難以隔離高金額項目、人工過帳與重複項。
- 手動篩選、公式、樞紐分析表與供應商比較既緩慢，也不易一致重現。
- 快速得出的結論仍需可追溯的佐證、明確的狀態標籤，以及具責任歸屬的人員複核。

## 效益

- 從瞭解與醒目標示，逐步進展到公式、樞紐分析表、例外項目與優先順序。
- 加速交易初篩，同時保留存取底層紀錄的能力。
- 建立可稽核的輸出，讓另一位複核者可以重現並質疑結果。
- 由團隊持續掌握結論、專業判斷與後續行動。

## 示範步驟

在 [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx) 執行全部六個漸進式階段：

```mermaid
flowchart LR
    A["1. 瞭解"] --> B["2. 醒目標示、篩選與排序"]
    B --> C["3. 公式旗標與解說"]
    C --> D["4. 樞紐分析表與圖表"]
    D --> E["5. 例外項目與供應商"]
    E --> F["6. 前 5 名與複核"]
```

### 60 分鐘主線

以下各階段的逐步操作請參閱[實驗手冊](./lab.md)；可直接複製的提示語請參閱[提示語包](./prompt-pack.md)。

| 階段 | 時間 | 示範重點 |
| --- | ---: | --- |
| 準備 | 6 分鐘 | 開啟主要活頁簿、確認存取權與自動儲存，接著介紹提示語公式與三項習慣。 |
| 1. 瞭解 | 3 分鐘 — 示範／暖身 | 先熟悉工作表、欄位、期間、幣別與複核範圍。 |
| 2. 醒目標示、篩選與排序 | 4 分鐘 — 示範／暖身 | 產出高金額候選清單並整理候選分錄。 |
| 3. 公式旗標與解說 | 11 分鐘 — 實作 | 建立可重複執行的風險旗標，並請 Copilot 解說公式邏輯。 |
| 4. 樞紐分析表與圖表 | 9 分鐘 — 實作 | 彙整每月活動，顯示 12 月的 **Manual** 激增。 |
| 5. 例外項目與供應商 | 12 分鐘 — 實作 | 驗證重複、拆單與整數金額型態，再加入供應商狀態。 |
| 6. 前 5 名與複核 | 9 分鐘 — 實作 | 將最具力道的發現依優先順序排序，並記錄至 `Audit_Findings`。 |
| 最終複核 | 6 分鐘 — 複核 | 檢查來源、狀態標籤、解答鍵對齊情形與後續行動。 |
| **總計** | **60 分鐘** | **準備 6 分鐘＋示範／暖身 7 分鐘＋實作 41 分鐘＋複核 6 分鐘。** |

可選的示範後延伸練習：

- **選修 A — 活頁簿 04 的 Excel Python：** 在 [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx) 中使用 Python in Excel 量化所選型態。
- **選修 B — 活頁簿 04 的 Expenses 重複項目：** 在 [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx) 中調查重複及反覆出現的費用申報。
- **選修 C — 公司稅：** 將相同複核方法套用到 [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)。

## 示範成果

活動結束時，講師／團隊將產出：

- 活頁簿概覽與醒目標示的高金額候選清單。
- 具可解釋邏輯且可稽核的公式旗標。
- 顯示 12 月 **Manual** 激增的每月樞紐分析表與圖表。
- 經驗證的例外項目候選清單與供應商風險旗標。
- 依優先順序排列並記錄在 `Audit_Findings` 的前 5 名，且已與 `Trainer_Answer_Key` 交叉比對。

## 先決條件

- Microsoft 365 Copilot 授權。
- 桌面版或網頁版 Excel。
- 啟用自動儲存及**允許編輯**的 OneDrive 或 SharePoint。
- 選修 A 可另外使用 Python in Excel 功能。

## 套件檔案

| 檔案 | 用途 |
| --- | --- |
| [`./lab.md`](./lab.md) | 60 分鐘主線與選修延伸的逐步實驗手冊。 |
| [`./prompt-pack.md`](./prompt-pack.md) | 各階段可直接使用的提示語。 |
| [`./instructor-guide.md`](./instructor-guide.md) | 引導提示、時間掌控與複核指南。 |
| [`../../data-files/04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx) | **409 KB**；3,600 筆 GL ＋ 450 筆 Expenses ＋ 25 家 Vendors ＋ 16 名 Employees ＋ Budget vs Actual ＋ `Audit_Findings` ＋ `Trainer_Answer_Key`。 |
| [`../../data-files/05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx) | **13 KB**；僅限選修 C。 |
| 在地化文件 | English（[`../../README.md`](../../README.md)）是主要權威版本。翻譯：[简体中文](../zh-CN/README.md) · **繁體中文** · [日本語](../ja/README.md) · [한국어](../ko/README.md)。 |

## 快速參考

### 7 段式提示語公式

`扮演 [角色]。使用 /[檔案] [執行任務]。聚焦於 [重要事項]。提供 [格式]。保持 [長度／語氣／對象]。說明每個重點的來源。`

### 狀態標籤

- `✓ Confirmed` — 已由核實的來源直接佐證。
- `≈ Inferred` — 根據既有證據推論。
- `? Assumed` — 取決於明確的假設。
- `⇄ Conflicting` — 證據指向不同方向。
- `… Unresolved` — 仍需更多證據或後續追查。

### 六個複核問題

1. **Source** — 資訊來自何處？
2. **Evidence** — 哪筆紀錄或計算支持此項觀點？
3. **Status** — 是否屬於 confirmed、inferred、assumed、conflicting 或 unresolved？
4. **Audience** — 誰會使用此資訊，需要多詳細？
5. **Action** — 團隊接下來應驗證或採取什麼行動？
6. **Professional boundary** — 是否維持在示範範圍內，且避免將內容呈現為專業建議？
