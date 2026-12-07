# Store Sales Root-Cause Agent（门店销售根因分析智能体）

[English](README.md) | [繁體中文](README.zh-TW.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja-JP.md) | [한국어](README.ko-KR.md)

**从销售下滑到调查计划：** 这是一个简短的 Python 演示，由运行在 Microsoft Foundry 模型上的三个 AI 角色，帮助 Juniper Lane 区域运营负责人（Regional Operations Lead）了解 Riverside 门店鞋类（Footwear）销售为何急剧下滑。

**适用对象：** 向零售客户介绍 Microsoft Foundry 的 MTT。 **形式：** 一条命令、一份报告、无前端界面。 **演示时间：** 完成设置后 10-15 分钟。

## 业务场景

Juniper Lane 现有的 [Weekly Store Performance & Promotion Review](../../Copilot/Weekly%20Store%20Performance%20%26%20Promotion%20Review/README.md) 已经展示了**发生了什么**。在 2025-W19 至 2025-W22 期间，Riverside 鞋类销售在 W20 急剧下滑，并持续低于每周 `$54,000` 的目标：

| 报告周次 | 鞋类净销售额 | 目标达成率 |
|---|---:|---:|
| 2025-W19 | `$51,862` | 96.0% |
| 2025-W20 | **`$36,161`** | **67.0%** |
| 2025-W21 | **`$42,438`** | **78.6%** |
| 2025-W22 | **`$35,309`** | **65.4%** |

Riverside 门店在 W22 的反馈指出，顾客询问更宽的尺码，而且有好几位顾客因为找不到 size 11 而离开。区域运营负责人现在手上有此前 Copilot 回顾所缺少的每日库存与门店运营明细文件。

`Footwear Refresh` 是 20% 促销，W19 至 W24 仅适用于 Metro North 的 Harbor Central 和 Pine Street。Riverside 位于 Coastal East，目前不在范围内。

决策问题如下：

> 为什么 Riverside 门店的鞋类净销售额在 2025-W20 急剧下滑，直到 2025-W22 仍远低于目标？在将库存调拨到 Riverside，或将 Riverside 纳入 `Footwear Refresh` 促销之前，运营团队应该先核查什么？

| | |
|---|---|
| **目标** | 对可能的解释排序，并确定接下来的核查事项。 |
| **你来运行** | 一条 Python 命令。 |
| **你会得到** | 一份报告，包含证据、未知事项，以及可直接据以行动的核查清单。 |

## 60 秒演示故事

> “Riverside 的鞋类销售在一周内从约 $52,000 跌到 $36,000。`Footwear Refresh` 目前只覆盖 Metro North，不包含 Riverside。在团队决定把库存调拨到 Riverside，或将该门店纳入这项 20% 促销之前，区域运营负责人想知道原因。这个演示把一个固定问题交给三个角色处理：数据分析师对照每周报表，验证 2,240 条每日款式与尺码组记录；过往案例复核员查阅两份此前的门店复盘；报告撰写者则对各种解释排序，并列出仍然缺失的信息。重点不是让 AI 直接断定成因，而是把庞大且可追溯的数据集，转化为更精简、更完善的调查计划。”

## 痛点与价值

| 痛点 | 演示展示的内容 |
|---|---|
| 每周汇总能看出下滑，却看不出是否由现货供应不足造成 | 对照连续的库存台账，检查各款式与尺码组的每日库存 |
| 门店的一条评论容易被误当成证据 | 将结构化数据与门店反馈视为不同性质的证据 |
| 销售回升容易被归功于某一个明显的变化 | 将 W21 的销量回升，与无法解释的售价和商品结构变化区分开来 |
| 相似的过往案例容易主导讨论 | 过往复盘用来指引核查方向，但不作为当前成因的证明 |

## 演示的运作方式

一条命令先检查本地文件，然后由三个角色依次工作：

| 角色（代码中显示的名称） | 负责的工作 |
|---|---|
| **数据分析师**（`DataAnalysisAgent`） | 将 2,240 条每日记录与每周报表对账，检查大码与宽楦尺码的现货供应，并对比进店客流、到货情况和鞋类部门组长的排班 |
| **过往案例复核员**（`KnowledgeAgent`） | 读取一份相关的尺码配货复盘，以及一份不相符的促销陈列复盘 |
| **报告撰写者**（`ReportAgent`） | 对各种解释排序、指出证据缺口，并提出接下来的核查事项 |

文件验证与计算由 Python 工具完成。Microsoft Agent Framework 会将这些证据依次传递给三个角色，再由一个现有的 Microsoft Foundry 模型部署撰写最终的调查报告。本演示不会创建任何 Foundry 智能体或部署，只会调用现有的模型。

## 为什么选用 Foundry 与 Agent Framework

把 CSV 粘贴到聊天窗口里，适合临时性的探索。本实验展示的是面向较大型零售数据集、可重复运行的智能体工作流：

- 在发出任何模型请求之前，Python 会先验证 2,424 行数据。
- 每日销量与销售额必须与每周报表中的 16 行鞋类数据完全吻合。
- 每个角色只负责一项工作，报告拿到的是有依据的计算结果，以及相关的过往案例。
- 通过 Microsoft Entra 登录现有的 Foundry 项目；演示中不存储任何 API 密钥。

这是一个面向开发者的实验（developer lab），而不是门户智能体或仅靠提示词上传文件的演示。如果学习目标是创建对话式知识智能体，请使用 Agent Builder 或 Copilot Studio；如果目标是借助确定性的本地工具开展可重复的多智能体调查，则使用本案例。

## 数据

前三份 CSV 是 Copilot 场景中未经修改的副本。每日数据文件则是新增的合成数据。全部 2,424 行数据均为虚构。

| 文件 | 行数 | 内容 |
|---|---:|---|
| [store_weekly_sales.csv](data/store_weekly_sales.csv) | 64 | 四家门店的每周销售额、目标、销量、毛利率与促销标记 |
| [promo_calendar.csv](data/promo_calendar.csv) | 3 | 鞋类、服装与厨房用品的促销期间 |
| [store_feedback.csv](data/store_feedback.csv) | 5 | 门店意见，包括 Riverside 在 W22 提出的尺码供应反馈 |
| [footwear_daily_inventory_sales.csv](data/footwear_daily_inventory_sales.csv) | 2,240 | 五个款式、四个尺码组的每日库存、到货、销量与净销售额 |
| [store_daily_ops.csv](data/store_daily_ops.csv) | 112 | 每日鞋类配送车状态、进店客流与鞋类部门组长 |

新增的每日库存数据，对每家门店、每个款式、每个尺码组各自遵循一条连续的台账。周二/周五的补货、现货供应、销量与净销售额彼此关联，而不是各自独立生成的汇总数字。主力尺码与大码/宽楦的需求被刻意设计得足够真实、值得调查，但这些记录仍然是合成的教学数据。

标题中的缺货占比以**每周 70 个大码/宽楦开店格位**衡量：5 个款式 × 2 个尺码组 × 7 天。例如 Riverside W20 是 70 个格位中 47 个开店时为 0。这表示台账里的尺码供应断档，并不等于直接测得顾客流失需求。

例如，下表是 Riverside 在 W20 每天一行的 `FW-101 / Wide (10W-12W)` 数据，是 2,240 行台账中一个便于演示者讲解的小片段：

| 日期 | 期初库存（双） | 到货（双） | 售出（双） | 鞋类配送车 |
|---|---:|---:|---:|---|
| 2025-05-12 | 10 | 0 | 8 | 无预定配送 |
| 2025-05-13 | 13 | 11 | 9 | 部分到货 |
| 2025-05-14 | 4 | 0 | 4 | 无预定配送 |
| 2025-05-15 | 0 | 0 | 0 | 无预定配送 |
| 2025-05-16 | 0 | 0 | 0 | 未到货 |
| 2025-05-17 | 0 | 0 | 0 | 无预定配送 |
| 2025-05-18 | 0 | 0 | 0 | 无预定配送 |

列定义、通俗名词对照、验证规则与证据边界，请参阅 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)（英文，是技术参考的唯一来源）。报告还会读取[尺码配货先例](knowledge/review_2024_size_curve_allocation.md)与[促销陈列反例](knowledge/review_2024_promo_display_mismatch.md)。

## 零售术语对照（演示者专用）

下表整理了数据与报告中的主要用语。程序输出与生成的报告均为英文；向客户讲解时，可使用中间一列的简体中文零售常用说法。

| 英文用语 | 简体中文用语 | 在本演示中的含义 |
|---|---|---|
| broken size run | 断码 | 某款式的部分尺码库存为零；即使其他尺码仍有货，顾客也买不到自己的尺码 |
| wide fit | 宽楦 | 楦型较宽的鞋款；对应本演示的尺码组 `Wide (10W-12W)` |
| replenishment | 补货 | 鞋类补货按固定排程，只在周二和周五到货 |
| foot traffic | 进店客流量 | 门口计数器每日记录的整家门店进店人次 |
| gross margin | 毛利率 | 每周数据提供的毛利百分比；不含成本、运费、损耗与商品结构的明细 |
| average selling price | 平均售价 | 鞋类净销售额除以售出双数；会随价格、折扣或商品结构而变动 |
| Footwear department lead | 鞋类部门组长 | 该门店当日负责鞋类部门的当班人员（例如 `DL-03`） |
| hypothesis | 假设 | 根据数据与过往案例提出、有待核查的可能解释，不是已证实的原因 |

> **尺码换算提醒：** `US 11 约 29 cm`，仅供演示讲解的概略对照；实际换算会因品牌而异，请以品牌尺码表为准。

## 一份有用的结果是什么样子

具体措辞可能各不相同，但一份完整的报告应该：

- 呈现 Riverside 四周的销售结果，以及 W20-W22 未达目标的情况；
- 以 70 个格位中的缺货分子、配送事件、每 1,000 名进店顾客售出双数，以及反例（例如未到货当日仍有销售）评估 `US 11-12` 与 `Wide (10W-12W)` 的断码假设；
- 说明多出的 62 双可支持 W21 回升在销量层面的表现，而金额回升的一部分仍属于价格或商品结构的疑问；
- 将缺少促销覆盖视为有用的背景，而不是已证实的成因；
- 对比 Hillcrest 与 Metro North 同行，呈现支持和反驳促销假设的双向证据；
- 不归咎于新任部门组长（`DL-03`），也不假设稳定的门口客流就代表需求没有改变；
- 指出缺失的流失销售、实地盘点、配送中心（DC）出货清单，以及成本/运费/损耗/商品结构证据；
- 建议在把库存调拨到 Riverside 或将 Riverside 纳入促销之前先进行核实，并在结尾划清由人做最终决策的界线。

## 开始演示

请按照 [setup.zh-CN.md](setup.zh-CN.md#开始之前) 中的六个步骤操作。

你需要 Windows PowerShell、Python、Azure CLI，以及一个已有模型部署的现有 Foundry 项目。**模型请求会产生费用。** 演示程序的输出与生成的报告均为英文，详见 setup 第 5 步。

## 核心要点与讲解提示

- **从发现到调查：** Copilot 案例展示发生了什么；这个 Foundry 案例则追问为什么，以及接下来该核查什么。
- **工具负责计算，智能体负责解释：** 2,240 行台账与每周的精确对账都由 Python 验证；模型则把证据整理成易读的调查报告。
- **是假设，不是定论：** 由区域运营负责人决定运营上的应对措施。本演示绝不会变更库存、下单补货、设置促销，或归咎于任何员工。

## 附录：Microsoft Learn 对应

**课程：** [AI-3026-A: Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/courses/ai-3026)

| Learn 模块 | 在本演示中的应用 |
|---|---|
| [Develop an AI agent with Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/) | 连接到 Foundry，并将本地的零售分析与文档读取函数公开为智能体工具 |
| [Orchestrate a multi-agent solution using Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/) | 应用顺序编排（sequential orchestration）：数据分析、过往案例复核，再基于共享证据撰写报告 |

这是将上述学习目标延伸到特定行业的应用，并非取代官方实验。智能体角色在本地运行，并调用现有的模型部署。
