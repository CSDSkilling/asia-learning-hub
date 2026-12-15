**语言：** [English (Primary)](../../prompt-pack.md) · **简体中文** · [繁體中文](../zh-TW/prompt-pack.md) · [日本語](../ja/prompt-pack.md) · [한국어](../ko/prompt-pack.md)

# Excel Copilot 财务审计渐进式提示词包

[English（`../../prompt-pack.md`）](../../prompt-pack.md) 是主要权威版本；本文件为其简体中文翻译。

与 [README](./README.md)、[实验指南](./lab.md)和[讲师指南](./instructor-guide.md)配合使用。

## 1. 阶段 1 — 理解工作簿（提示词）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
用 5 个要点为一名新的审计团队成员总结 General_Ledger 表：日期范围、总行数、按 Source 和 Entity 分类，以及负数金额或文本时间戳等数据异常。
```

## 2. 阶段 1 — 理解工作簿（跟进）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
在 General_Ledger 中，哪些列可帮助我们识别异常的 Manual 日记账？此工作簿中的哪些其他工作表包含参考数据？请勿打开或读取 Trainer_Answer_Key。
```

## 3. 阶段 2 — 基础编辑：突出显示、筛选与排序（提示词）

- **位置：**`General_Ledger` — `Local Amount`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
在 General_Ledger 中，将 Local Amount 大于 50,000 或小于 -50,000 的单元格突出显示，使用浅红色填充和深红色文字。
```

## 4. 阶段 2 — 基础编辑：突出显示、筛选与排序（跟进）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
筛选 General_Ledger，仅显示 Source = Manual，并按 Local Amount 从大到小排序。然后列出金额最大的 3 条正数 Manual 条目以及金额最小（负数绝对值最大）的 Manual 条目。
```

- **状态：**在阶段 3 前清除筛选，并将 `Journal ID` 排序恢复为 A→Z。

## 5. 阶段 3 — 公式标记与公式说明（提示词）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
在 General_Ledger 中添加一个名为 Self_Approved 的列，当 Prepared By 等于 Approved By 时显示 Yes；再添加一个名为 Late_Posting 的列，当 Posting Time 晚于 20:00 时显示 Yes。
```

## 6. 阶段 3 — 公式标记与公式说明（跟进 1）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
General_Ledger 中有多少笔 Manual 日记账同时满足 Self_Approved = Yes 和 Late_Posting = Yes？请列出它们的 Journal ID、Description 和 Local Amount。
```

## 7. 阶段 3 — 公式标记与公式说明（跟进 2）

- **位置：**`General_Ledger` — `Late_Posting`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
逐步解释 General_Ledger 中 Late_Posting 列的公式，并验证当 Posting Time 是等于 20:00 的文本（例如 JRN-001658）时，公式返回什么结果。
```

- **状态：**阶段 3 后清除筛选。

## 8. 阶段 4 — 可视化模式：数据透视表与图表（提示词）

- **位置：**`General_Ledger`；在新工作表上创建 PivotTable
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
基于 General_Ledger 的 GeneralLedgerTable，在新工作表上创建一个 PivotTable，将 Posting Date 按 Month 分组作为行，将 Source 作为列，并将 Count of Journal ID 和 Sum of Local Amount 作为值。
```

## 9. 阶段 4 — 可视化模式：数据透视表与图表（跟进）

- **位置：**新数据透视表工作表
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
创建一个图表，按月显示 Manual 日记账的 Count，并说明数据透视表中哪一个月最为突出。
```

## 10. 阶段 5 — 查找异常项并核对供应商（提示词）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **状态：**阶段 5 前切换回 `General_Ledger`。

```text
在 General_Ledger 中找出看起来异常的日记账：在同一 Posting Date 向同一 Vendor ID 过入相同金额、略低于 SGD 25,000 的金额，以及 12 月金额为 SGD 1,000 整数倍（含负数）的 Manual 日记账。说明每项为何异常。
```

## 11. 阶段 5 — 查找异常项并核对供应商（跟进）

- **位置：**`General_Ledger` 和 `Vendors`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
在 Vendors 中查找每个 Vendor ID，并标记 General_Ledger 中与 Dormant 或 Related Party 供应商相关的日记账。
```

## 12. 阶段 6 — 对前 5 项排序并复核（提示词）

- **位置：**`General_Ledger` 和 `Audit_Findings`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
按优先级总结 General_Ledger 中我的前 5 个异常，并列出 Journal ID、Local Amount、异常原因以及应要求补充的证据，供记录到 Audit_Findings。
```

- **状态：**打开 `Trainer_Answer_Key` 前，手动将前 5 项复制到 `Audit_Findings`。

## 13. 可选延伸 A — 使用 Python in Excel 进行高级分析（提示词）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **状态：**可选 A 前切换回 `General_Ledger`。

```text
在 Excel 中使用 Python 分析 General_Ledger 的 GeneralLedgerTable，按小时和 Source 分析 Posting Time（绘制图表），并检查每个 Currency 的 FX Rate 一致性，以标记任何异常值。
```

## 14. 可选延伸 B — Expenses 重复项（提示词）

- **位置：**`Expenses`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
在 Expenses 的 ExpensesTable 中查找重复报销单，以及 Approver 等于 Employee ID（自我批准标记）的报销单。
```

## 15. 可选延伸 C — 企业所得税复核：Tax_Adjustments（提示词）

- **位置：**`Tax_Adjustments`
- **文件：**[`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)
- **状态：**仅在可选 C 时打开 `05_Corporate_Tax_Computation.xlsx`。

```text
以高级审计员的身份，在 Tax_Adjustments 工作表中列出 Evidence Status 不是 Provided 的项目，并注明仍需补充的证据和对应行。说明这些是培训假设，而不是税务建议。
```

## 16. 可选延伸 C — 企业所得税复核：Review_Summary（提示词）

- **位置：**`Review_Summary`
- **文件：**[`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)

```text
以高级审计员的身份，在 Review_Summary 中为每个领域起草结论和后续行动，并明确仍需补充的证据。不提供税务意见：这些均为培训假设。
```

- **状态：**`Tax_Computation` 需手动追溯，不提供 Copilot 提示词。

Copilot 提出建议，团队负责核实。仅用于训练，不构成审计或税务建议。
