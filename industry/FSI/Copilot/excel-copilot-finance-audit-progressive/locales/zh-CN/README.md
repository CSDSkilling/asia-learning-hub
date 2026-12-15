**语言：** [English (Primary)](../../README.md) · **简体中文** · [繁體中文](../zh-TW/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md)

# Microsoft 365 Copilot in Excel — 渐进式财务与审计演示

> [!WARNING]
> 本套材料使用 Meridian Retail Group Pte. Ltd. 的虚构训练数据。Copilot 负责提出建议，团队负责核实；本材料不构成审计、税务或信贷建议。

## 情境

一支 FSI 信贷、财务与审计团队正在审核借款人 **Meridian Retail Group Pte. Ltd.**。该公司在 SG/MY/TH 设有 18 家门店、1 个电子商务平台和 3 个配送中心（DCs）。截至 2026 年 12 月 31 日的 FY2026，集团报告如下：

- 收入 SGD 151.8M，同比增长 20.1%；毛利 SGD 45.1M，同比增长 15.1%。
- 运营支出 SGD 39.6M，同比增长 25.7%；PBT SGD 5.5M，同比下降 28.6%。
- 存货 SGD 29.7M，同比增长 42.8%；贸易应收款 SGD 13.9M，同比增长 67.5%。
- 董事会截止日期为 2027 年 2 月 20 日，需说明业绩恶化原因并确定复核优先事项。

本套材料采用一份**真实感强、范围扩展后的单一工作簿数据集**：3,600 笔按时间顺序排列的总账分录、450 笔多币种费用报销、25 家区域供应商和 16 名员工。异常情况自然隐藏在 9 月、11 月和 12 月之间的真实、非剧透式会计描述中。课程将从初学者导览循序渐进到 Copilot in Excel 的高级分析，全程无需更换工作簿。

## 痛点

- 在数千笔交易中抽样，可能遗漏横跨账户、月份和币种的模式。
- 要从超过 3,600 行中筛出高价值项目、手工过账和重复项并不容易。
- 手动筛选、使用公式、制作数据透视表和比较供应商耗时较长，且难以一致复现。
- 即使结论生成很快，仍需具备可追溯证据、清晰状态标签和负责任的人工复核。

## 效益

- 从理解与突出显示，循序渐进到公式、数据透视表、异常项和优先级排序。
- 加快交易分流，同时保留对底层记录的访问。
- 生成可供审计的输出，便于其他复核人员复现并质询。
- 让团队始终掌控结论、专业判断和后续行动。

## 演示步骤

在 [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx) 中完成全部六个渐进阶段：

```mermaid
flowchart LR
    A["1. 理解"] --> B["2. 突出显示、筛选与排序"]
    B --> C["3. 公式标记与说明"]
    C --> D["4. 数据透视表与图表"]
    D --> E["5. 异常项与供应商"]
    E --> F["6. 前 5 项与复核"]
```

### 60 分钟主线

所有阶段的分步操作请参阅[实验指南](./lab.md)；可直接复制的提示词请参阅[提示词包](./prompt-pack.md)。

| 阶段 | 时间 | 展示内容 |
| --- | ---: | --- |
| 准备 | 6 分钟 | 打开主工作簿，确认访问权限和 AutoSave，然后说明提示词公式及三项习惯。 |
| 1. 理解 | 3 分钟 — 演示/热身 | 了解工作表、字段、期间、币种和复核范围。 |
| 2. 突出显示、筛选与排序 | 4 分钟 — 演示/热身 | 找出高价值候选清单并整理候选分录。 |
| 3. 公式标记与说明 | 11 分钟 — 实操 | 创建可重复使用的风险标记，并让 Copilot 解释公式逻辑。 |
| 4. 数据透视表与图表 | 9 分钟 — 实操 | 汇总每月活动并揭示 12 月的 **Manual** 峰值。 |
| 5. 异常项与供应商 | 12 分钟 — 实操 | 核实重复、拆分和整数金额模式，再补充供应商状态。 |
| 6. 前 5 项与复核 | 9 分钟 — 实操 | 对最重要的发现排序，并记录到 `Audit_Findings`。 |
| 最终复核 | 6 分钟 — 复核 | 检查来源、状态标签、与答案对照情况和后续行动。 |
| **总计** | **60 分钟** | **准备 6 分钟 + 演示/热身 7 分钟 + 实操 41 分钟 + 复核 6 分钟。** |

可选的演示后延伸内容：

- **可选 A — 在 04 中使用 Python in Excel：**在 [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx) 中使用 Python 量化所选模式。
- **可选 B — 在 04 中检查 Expenses 重复项：**在 [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx) 中调查重复和反复报销。
- **可选 C — 企业所得税：**将该复核方法应用于 [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)。

## 演示成果

课程结束时，主讲人/团队将产出：

- 工作簿概览和突出显示后的高价值候选清单。
- 具有可解释逻辑、可供审计的公式标记。
- 每月数据透视表和图表，用以揭示 12 月的 **Manual** 峰值。
- 经核实的异常项清单和供应商风险标记。
- 记录在 `Audit_Findings` 中并与 `Trainer_Answer_Key` 对照后的优先排序前 5 项。

## 前置条件

- Microsoft 365 Copilot 许可证。
- 桌面版或网页版 Excel。
- 已启用 AutoSave 和 **Allow editing** 的 OneDrive 或 SharePoint。
- 可选 A 需要 Python in Excel 功能。

## 本套材料文件

| 文件 | 用途 |
| --- | --- |
| [`./lab.md`](./lab.md) | 60 分钟主线及可选延伸内容的分步实验指南。 |
| [`./prompt-pack.md`](./prompt-pack.md) | 每个阶段可直接使用的提示词。 |
| [`./instructor-guide.md`](./instructor-guide.md) | 引导提示、节奏安排和复核指引。 |
| [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx) | **409 KB**；3,600 笔总账分录 + 450 笔 Expenses + 25 家 Vendors + 16 名 Employees + Budget vs Actual + `Audit_Findings` + `Trainer_Answer_Key`。 |
| [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx) | **13 KB**；仅用于可选 C。 |
| 本地化文档 | [English（`../../README.md`）](../../README.md) 是主要权威版本；翻译版本：[简体中文](./README.md) · [繁體中文](../zh-TW/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md)。 |

## 快速参考

### 7 部分提示词公式

`Act as [role]. [Task] using /[file]. Focus on [what matters]. Give me [format]. Keep it [length / tone / audience]. Show where each point comes from.`

### 状态标签

- `✓ Confirmed` — 由已核实来源直接支持。
- `≈ Inferred` — 基于现有证据推理得出。
- `? Assumed` — 依赖明确假设。
- `⇄ Conflicting` — 证据指向不同方向。
- `… Unresolved` — 需要更多证据或后续跟进。

### 六项复核问题

1. **来源** — 信息来自哪里？
2. **证据** — 哪条记录或计算支持该点？
3. **状态** — 该点是已确认、推断、假设、冲突还是未解决？
4. **受众** — 谁将使用该信息，需要何种详细程度？
5. **行动** — 团队下一步应核实或执行什么？
6. **专业边界** — 是否保持在演示范围内，并避免把内容表述为建议？
