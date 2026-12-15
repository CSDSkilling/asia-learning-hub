**語言：** [English (Primary)](../../prompt-pack.md) · [简体中文](../zh-CN/prompt-pack.md) · **繁體中文** · [日本語](../ja/prompt-pack.md) · [한국어](../ko/prompt-pack.md)

# Excel Copilot 財務稽核漸進式提示語包

搭配 [README](./README.md)、[實驗手冊](./lab.md) 與[講師指南](./instructor-guide.md) 使用。

> [!NOTE]
> English（[`../../prompt-pack.md`](../../prompt-pack.md)）是主要版本；本繁體中文版的提示語與內容應以其為準。

## 1. 階段 1 — 瞭解活頁簿（提示語）

- **位置：** `General_Ledger`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
請為新任稽核團隊成員將 General_Ledger 表格摘要成 5 個重點：日期範圍、資料列總數、依 Source 與 Entity 的分布，以及負數金額或文字時間戳記等資料異常。
```

## 2. 階段 1 — 瞭解活頁簿（追問）

- **位置：** `General_Ledger`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
這個表格中的哪些欄位有助於找出異常的 Manual 分錄；活頁簿中哪些其他工作表含有參考資料？請勿開啟或讀取 Trainer_Answer_Key。
```

## 3. 階段 2 — 基本編輯：醒目標示、篩選與排序（提示語）

- **位置：** `General_Ledger` — `Local Amount`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
請將 Local Amount 大於 50,000 或小於 -50,000 的儲存格，以淺紅色填滿及深紅色文字醒目標示。
```

## 4. 階段 2 — 基本編輯：醒目標示、篩選與排序（追問）

- **位置：** `General_Ledger`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
請篩選表格，只顯示 Source = Manual，並依 Local Amount 從大到小排序。接著列出前 3 筆正數 Manual 分錄，以及金額最小的 Manual 分錄。
```

- **狀態：** 在階段 3 前清除篩選條件，並將 `Journal ID` 排序還原為 A→Z。

## 5. 階段 3 — 公式旗標與公式解說（提示語）

- **位置：** `General_Ledger`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
新增名為 Self_Approved 的欄位，當 Prepared By 等於 Approved By 時顯示 Yes；並新增名為 Late_Posting 的欄位，當 Posting Time 晚於 20:00 時顯示 Yes。
```

## 6. 階段 3 — 公式旗標與公式解說（追問 1）

- **位置：** `General_Ledger`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
有多少筆 Manual 分錄同時符合 Self_Approved = Yes 與 Late_Posting = Yes？請列出其 Journal ID、Description 與 Local Amount。
```

## 7. 階段 3 — 公式旗標與公式解說（追問 2）

- **位置：** `General_Ledger` — `Late_Posting`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
請逐步解釋 Late_Posting 欄位的公式，並驗證當 Posting Time 的文字值等於 20:00（例如 JRN-001658）時的傳回值。
```

- **狀態：** 階段 3 後清除篩選條件。

## 8. 階段 4 — 視覺化型態：樞紐分析表與圖表（提示語）

- **位置：** `General_Ledger`；在新工作表建立樞紐分析表
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
請從 GeneralLedgerTable 在新工作表建立樞紐分析表，將 Posting Date 依 Month 分組作為列、Source 作為欄，並同時以 Count of Journal ID 與 Sum of Local Amount 作為值。
```

## 9. 階段 4 — 視覺化型態：樞紐分析表與圖表（追問）

- **位置：** 新建立的樞紐分析表工作表
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
請建立圖表顯示每月 Manual 分錄的 Count of Journal ID，並說明樞紐分析表中哪個月最突出。
```

## 10. 階段 5 — 找出例外項目並檢查供應商（提示語）

- **位置：** `General_Ledger`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **狀態：** 階段 5 前回到 `General_Ledger`。

```text
請找出看似異常的分錄：在同一 Posting Date 將相同金額過帳至同一 Vendor ID、略低於 SGD 25,000 的金額，以及 12 月金額為 SGD 1,000 整數倍（含負數）的 Manual 分錄。說明每項為何異常。
```

## 11. 階段 5 — 找出例外項目並檢查供應商（追問）

- **位置：** `General_Ledger` 與 `Vendors`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
請在 Vendors 工作表中查詢每個 Vendor ID，並將連結至 Status = Dormant 或 Related Party = Yes 的供應商的分錄加上旗標。
```

## 12. 階段 6 — 排列前 5 名並複核（提示語）

- **位置：** `General_Ledger` 與 `Audit_Findings`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
請依優先順序摘要前 5 個例外項目，包含 Journal ID、金額、異常原因，以及我們應要求補充的佐證。
```

- **狀態：** 開啟 `Trainer_Answer_Key` 前，先手動將前 5 名複製至 `Audit_Findings`。

## 13. 選修延伸 A — 使用 Python in Excel 進行進階分析（提示語）

- **位置：** `General_Ledger`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **狀態：** 選修 A 前回到 `General_Ledger`。

```text
在 Excel 中使用 Python 對 GeneralLedgerTable 進行分析：依小時與 Source 分析 Posting Time（繪製圖表），並檢查每種 Currency 的 FX Rate 一致性，以標記任何離群值。
```

## 14. 選修延伸 B — Expenses 重複項目（提示語）

- **位置：** `Expenses` — `ExpensesTable`
- **檔案：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
請在 ExpensesTable 中找出重複申報，以及 Approver 等於 Employee ID 的申報（自行核准旗標）。
```

## 15. 選修延伸 C — 公司稅複核：Tax_Adjustments（提示語）

- **位置：** `Tax_Adjustments`
- **檔案：** [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)
- **狀態：** 僅在選修 C 開啟 `05_Corporate_Tax_Computation.xlsx`。

```text
請以資深稽核員身分，在 Tax_Adjustments 工作表中列出 Evidence Status 不是 Provided 的項目、仍需的佐證，以及各項所在的資料列。請註明這些是訓練假設，而非稅務意見。
```

## 16. 選修延伸 C — 公司稅複核：Review_Summary（提示語）

- **位置：** `Review_Summary`
- **檔案：** [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)

```text
請以資深稽核員身分，在 Review_Summary 中為每個領域草擬結論與後續行動，並具名指出仍需的佐證。不提供稅務意見：這些是訓練假設。
```

- **狀態：** `Tax_Computation` 採手動追溯，沒有 Copilot 提示語。

Copilot 提出建議，團隊負責驗證。此為訓練練習，不是稽核或稅務建議。
