# Credit Delinquency Root-Cause Agent

[English](../../README.md) | [繁體中文（台灣）](../zh-tw/README.md) | [简体中文](../zh-cn/README.md) | [日本語](../ja-jp/README.md) | [한국어](../ko-kr/README.md)

**从逾期激增走向调查计划：** 这是一个简短的 Python 演示，三个 AI 角色在同一个 Microsoft Foundry 模型上运行，帮助 Credit Risk Manager 在更改授信审批规则之前决定应检查哪些内容。

**受众：** 向金融服务客户演示 Microsoft Foundry 的 MTT。**形式：** 一个命令、一份报告、无前端。

> **仅供演示。** 本案例中的所有公司、贷款、人员、产品、控制措施和事件均为虚构。请勿将报告用作信用决策、授信审批建议、欺诈认定或生产策略。

## 业务场景

Contoso Bank 是一家虚构的零售贷款机构。其 Digital Unsecured Personal Loan 组合通常每月的放款批次包含 1,000 笔合成贷款。在这个教学样本群中，早期逾期是指贷款在发放后的 90 个日历日内，曾在任意时点达到至少 30 天逾期未还（`ever_30dpd_within_90d`）。

截至 `2026-08-05` 数据截止日，以下四个批次均已完成 90 天观察期：

| 放款批次 | 2026-01 | 2026-02 | 2026-03 | 2026-04 |
|---|---:|---:|---:|---:|
| 早期逾期率 | 2.00% | 2.50% | **4.80%** | 2.10% |
| 逾期笔数／入账笔数 | 20 / 1,000 | 25 / 1,000 | **48 / 1,000** | 21 / 1,000 |

Credit Risk Manager 知道发生了**什么**变化，但不知道变化的**原因**。新的 `CAMP-SPRING` 获客活动于 `2026-03-02` 开始并一直持续到 4 月，`TEAM-D` 在 3 月加入，而收入验证 fallback 在这两个事件之前就已增加。本演示要回答的问题是：

> Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?

| 证据线索 | 此演示的确切观察值 |
|---|---|
| fallback 漂移最先出现 | `stated_fallback` 在 `2026-02 H2` 达到 **16.0%**，早于 `CAMP-SPRING` 首次出现的 `2026-03-02`，也早于 `TEAM-D` 首次出现的 `2026-03-11`。 |
| 3 月构成变化 | `stated_fallback` 在 `2026-03` 达到 **38.0%**；1 月至 3 月的率与组合分解表明，`+2.80 pp` 的增幅中有 **+2.42 pp** 归因于 fallback 构成。 |
| 相互竞争的解释未同步变化 | `CAMP-SPRING` 在 4 月仍持续，但 fallback 组从 3 月的 160 笔降至 4 月的 30 笔；`TEAM-D` 继续出现于 3 月 `2/120` 和 4 月 `3/160`，组合早期逾期率回落至 2.10%。 |

| | |
|---|---|
| **目标** | 对可能的解释排序，并选择有证据支持的检查项。 |
| **运行方式** | 一个 Python 命令。 |
| **获得结果** | 一份报告，包含主导假设、相互竞争的解释、证据缺口和下一步检查。 |

## 痛点与收益

| 痛点 | 此演示展示的内容 |
|---|---|
| 月度总计显示出激增，但没有显示机制。 | 贷款级工具会比较收入验证路径、营销活动、评分区间组合和复核路由。 |
| 多个条件几乎在同一时间发生变化。 | 率与组合分解可区分构成变化和组内比率变化。 |
| 过去的类似事件可能使团队产生偏见。 | 两份过往复核用于指导检查，但不会把历史根因当作当前证据。 |
| 有说服力的论点可能将观察结果变成决策。 | 最终报告会说明假设、证据限制和人工责任，而不会更改策略或指责某个团队。 |

## 演示的工作方式

您运行一个命令。随后三个角色依次工作，并将各自结果传递给下一个角色：

| 输出中显示的角色 | 工作内容 |
|---|---|
| **Data analyst** (`DataAnalysisAgent`) | 验证并聚合全部 4,000 条贷款记录；计算精确的批次、验证、营销活动和复核团队证据。 |
| **Past-case reviewer** (`KnowledgeAgent`) | 读取一份相关的收入验证复核和一份对比性的联名卡欺诈复核，然后说明各自适用或不适用的原因。 |
| **Report writer** (`ReportAgent`) | 合并证据、对解释排序、列出证据缺口并提出检查项。 |

Python 工具负责计算和验证数字，因此模型不会根据原始记录推断数值。Microsoft Agent Framework 会将精简的 JSON 证据包依次从 `DataAnalysisAgent` 传递到 `KnowledgeAgent` 和 `ReportAgent`。工具输出和两份过往复核会发送到 Foundry 模型，因此不会只保留在您的电脑上。三个角色使用同一个现有 Microsoft Foundry 模型部署。

此演示不会在 Foundry 中创建 agent、项目、部署、API、数据库或前端。

## 关键结论与讲解要点

- **从检测到调查：** 仪表板或 Copilot 审阅可以显示逾期率变化。此演示会追问变化原因以及团队接下来应验证的内容。
- **工具负责计算；agent 负责解释：** 精确的笔数和比率来自 Python。模型会将证据转换为易读的调查内容。
- **假设，而非定论：** 报告会对解释排序，并记录仍然缺失的内容。这些都是假设；Credit Risk Manager 作出最终判断。
- **规模真实、上下文精简：** CSV 包含 4,000 笔合成贷款，但模型接收的是精简的聚合证据，而不是数千条原始记录。

## 开始演示

> **下一步：** 打开 [SETUP.md](SETUP.md)，从头到尾按顺序执行。您将登录、配置现有 Foundry 项目、运行调查并解释报告。

您需要 Python 3.11 或更高版本、Azure CLI，以及包含支持通过 Responses API 进行工具调用的模型部署的 Foundry 项目（Windows PowerShell/CMD 或 macOS/Linux bash/zsh）。**模型请求会产生费用。**

## 数据和相关资料

所有记录均为虚构。此演示使用全球性的教学场景，并未描述真实的 Contoso Bank 或任何监管阈值。

| 文件 | 内容 |
|---|---|
| [loan_originations.csv](../../data/loan_originations.csv) | 四个按月批次中的 4,000 笔合成已入账贷款 |
| [portfolio_monthly_summary.csv](../../data/portfolio_monthly_summary.csv) | 16 行月度数据，涵盖目标组合和三个仅供背景比较的产品 |
| [risk_monitoring_metrics.csv](../../data/risk_monitoring_metrics.csv) | 16 行月度风险数据，包含目标、供应商标签和风险评级 |
| [Income-verification review](../../knowledge/review_2025_income_verification_fallback.md) | 2025 年的相关过往案例，涉及验证超时和 fail-open 路径 |
| [Co-brand card fraud review](../../knowledge/review_2024_cobrand_card_synthetic_id_ring.md) | 2024 年的对比案例，涉及合成身份欺诈团伙 |

**数据字典：** [DATA_DICTIONARY.md](../../DATA_DICTIONARY.md) 仅提供英文版，其中定义了每个字段、固定计数表、公开量级参考、验证检查和证据边界。

## 附录：Microsoft Learn 内容对应

**课程：** [AI-3026-A: Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/courses/ai-3026)

| Learn 模块 | 在此演示中的应用 |
|---|---|
| [Develop an AI agent with Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/) | 连接 Foundry，并将本地验证和文档读取函数公开为 agent 工具 |
| [Orchestrate a multi-agent solution using Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/) | 应用[顺序编排](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/5-use-sequential-orchestration)：分析、过往案例复核，然后生成报告 |

这是这些目标的行业扩展，而非替代官方实验。agent 在本地针对现有模型部署运行。
