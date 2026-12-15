# Credit Delinquency Root-Cause Agent：设置

[English](../../SETUP.md) | [繁體中文（台灣）](../zh-tw/SETUP.md) | [简体中文](../zh-cn/SETUP.md) | [日本語](../ja-jp/SETUP.md) | [한국어](../ko-kr/SETUP.md)

请在同一个终端（Windows PowerShell、Windows 命令提示符或 macOS/Linux bash/zsh）中，按顺序运行本指南中的每个命令块。完成后，您将已运行调查并读取报告。

## 开始之前

### 需要准备的内容

- **操作系统与终端：** 命令适用于 Windows（PowerShell 和命令提示符）和 macOS/Linux（bash/zsh）。Windows PowerShell 是本案例的主要实测环境；macOS 和 Linux 命令遵循标准 POSIX 和 Python `venv` 约定，尚未在 macOS 或 Linux 上进行实际测试。
- **工具：** Python 3.11 或更高版本（在 Debian/Ubuntu Linux 上，还需安装 `python3-venv`，以确保 `venv` 和 `ensurepip` 可用）、Azure CLI，以及已克隆或下载此存储库的 VS Code。请在存储库根目录（包含 `industry` 的文件夹）打开终端。
- **Foundry 项目和模型部署：** 必须支持通过 Responses API 进行工具调用。此演示调用现有模型，不会创建项目、部署或已发布的 agent。如有需要，请参阅 [Set up Microsoft Foundry resources](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources)、[Create a project](https://learn.microsoft.com/en-us/azure/foundry/how-to/create-projects) 和 [Deploy models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/create-model-deployments)。
- **由项目所有者分配的访问权限：**
  - 项目上的 **Foundry User**，用于运行演示。
  - 仅当您还需要在门户中浏览时，才需要父级 Foundry 资源上的 **Reader**。仅有 Reader 权限无法运行此演示。
  - 如果要审阅计费成本，则需要所需范围内的 **Cost Management Reader**。
- **承担模型费用的批准。**

项目创建、模型部署和角色分配属于管理员任务。请勿为了规避所有者控制的权限错误而请求更高权限。请参阅 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry) 和 [SDK prerequisites](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview#prerequisites)。

### 时间与成本

- **设置：** 环境准备和包安装时间因计算机和包来源而异。
- **运行时间：** 程序先验证 4,000 条本地贷款记录，再向模型发送多个请求。运行时间取决于部署和区域。
- **费用：** 每次运行都会向模型发送计费请求。请在步骤 5 之前获得批准。
- **成本：** 尚未测量此案例的实际成本。请查看 [Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/) 和 [Foundry cost management](https://learn.microsoft.com/en-us/azure/foundry/concepts/manage-costs)。

## 分步设置

### 1. 登录 Azure

**原因：** 此演示使用您的 Azure 登录，不使用 API 密钥。

```sh
az login
```

确认帐户：

```sh
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**检查：** 租户和订阅拥有此 Foundry 项目。切勿将令牌或凭据复制到此存储库。

### 2. 收集项目详细信息

**原因：** 程序需要项目终结点和部署名称。

在 [Foundry portal](https://ai.azure.com) 中打开项目并记录：

- **项目终结点：** 完整的 HTTPS 项目终结点，而不是门户页面 URL。其形式类似 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。
- **模型部署名称：** 部署名称，可能与模型目录名称不同。

如有需要，请参阅 [Get your project connection details](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources#get-your-project-connection-details)。

**检查：** 所有者已确认该部署支持通过 Responses API 进行工具调用，并且有用于此演示的配额。

### 3. 安装 Python 包

**原因：** Python 工具会验证并聚合 4,000 笔合成贷款、读取两份过往复核，并运行顺序工作流。本地虚拟环境可将这些包与其他项目分开。

从存储库根目录进入此案例的 `source` 文件夹，验证 Python 3.11 或更高版本，创建 `.venv`，并直接使用适用于您的操作系统和 shell 的代码块将其激活：

**Windows (PowerShell):**

```powershell
if (Test-Path -LiteralPath '.\industry\FSI\Foundry\credit-delinquency-root-cause-agent\source\main.py') {
    Set-Location -LiteralPath '.\industry\FSI\Foundry\credit-delinquency-root-cause-agent\source' -ErrorAction Stop
    python --version
    python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 'Python 3.11+ required')"
    if ($? -and $LASTEXITCODE -eq 0) {
        python -m venv .venv
        if ($? -and $LASTEXITCODE -eq 0) { .\.venv\Scripts\Activate.ps1 }
    }
} else {
    Write-Error 'Run this command from the repository root (the folder containing industry).'
}
```

> 如果 PowerShell 因执行策略阻止运行 `Activate.ps1`，请仅为当前终端会话允许脚本，然后再次运行激活命令：
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> .\.venv\Scripts\Activate.ps1
> ```
>
> 如果公司组策略仍阻止 PowerShell 脚本，请打开 **Windows 命令提示符**，并按照 **Windows (Command Prompt)** 代码块执行步骤 3 至 5。

**Windows (Command Prompt):**

```bat
cd industry\FSI\Foundry\credit-delinquency-root-cause-agent\source && python --version && python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 'Python 3.11+ required')" && python -m venv .venv && .venv\Scripts\activate.bat
```

**macOS / Linux (bash / zsh):**

```bash
cd ./industry/FSI/Foundry/credit-delinquency-root-cause-agent/source && \
  python3 --version && \
  python3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 'Python 3.11+ required')" && \
  python3 -m venv .venv && \
  source .venv/bin/activate
```

> 在 Debian/Ubuntu Linux 上，如果 `python3 -m venv .venv` 报告缺少 `venv` 或 `ensurepip`，请先安装对应的 `python3-venv` 包，然后留在 `source` 文件夹运行 `python3 -m venv .venv && source .venv/bin/activate`，或返回存储库根目录重新运行完整命令块。

确认终端提示符显示 `(.venv)`，然后安装并检查锁定的包：

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (Command Prompt) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

**检查：** 终端提示符显示 `(.venv)`，且最后一行显示 **No broken requirements found.** 执行步骤 4 和 5 时，请继续停留在 `source` 文件夹中并保持 `.venv` 处于活动状态。如果之后打开了新终端，请先返回 `source`，并在步骤 5 之前重新运行适用于您的操作系统的激活命令。

### 4. 输入项目详细信息

**原因：** 演示从 Git 忽略的本地 `.env` 文件读取项目终结点和模型部署。

创建 `.env`（如果尚不存在），然后打开它：

**Windows (PowerShell):**

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    Copy-Item -LiteralPath .env.example -Destination .env -ErrorAction Stop
}
notepad.exe .env
```

**Windows (Command Prompt):**

```bat
if not exist .env copy .env.example .env
notepad .env
```

**macOS / Linux (bash / zsh):**

```bash
[ -f .env ] || cp .env.example .env
code .env
```

如果 `code` 不在您的 `PATH` 中，请在您偏好的文本编辑器中打开 `.env`。替换两个 `<...>` 占位符，保存并关闭编辑器：

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**检查：** 不得保留任何 `<...>`，文件中也不得包含 API 密钥。终端中已设置的环境变量优先于 `.env`；请移除所有冲突值。

### 5. 运行调查

**原因：** 程序会验证本地文件、计算证据、读取两份历史复核，并要求模型编写一份调查报告。

模型会收到以下固定问题：

```text
Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?
```

确认您位于 `source` 文件夹，且终端提示符显示 `(.venv)`（如果打开了新终端，请使用步骤 3 中适用于您的操作系统的命令重新激活 `.venv`）。此命令会发送**计费模型请求**：

```sh
python main.py
```

运行会将精简的工具证据和两份过往复核发送到 Foundry 模型；不会发送全部 4,000 条原始贷款记录。

**检查：** 程序会输出：

```text
Local inputs checked. Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

三个角色会按顺序运行。报告出现后，请继续执行步骤 6，不要再次运行该命令。如果出现红色 `Traceback`，请参阅下方“疑难解答”。

### 6. 阅读报告

**原因：** 仅当您能够解释证据支持什么、不支持什么以及 Contoso Bank 下一步应检查什么时，报告才有用。

首先确认每月早期逾期率：`2026-01 2.00% (20/1,000)`、`2026-02 2.50% (25/1,000)`、`2026-03 4.80% (48/1,000)` 和 `2026-04 2.10% (21/1,000)`。措辞和顺序可以不同，但笔数和比率不得不同。

| 可靠报告中预期的发现 | 含义 | 下一步检查 |
|---|---|---|
| `stated_fallback` 占比在 `2026-02 H2` 升至 16.0%，并在 `2026-03` 达到 38.0%。 | 验证 fallback 是主导调查假设，但并非已证实的原因；CSV 提供 2.5% 早期逾期目标，但没有当前 10% 全行 fallback 门槛。 | 查看决策引擎变更工单、`Vendor VerifiCore` 超时／fail-open 日志、抽样收入重新验证，并区分 2025 历史 10% 参考线与当前门槛。 |
| 1 月至 3 月的率与组合分解将 `+2.80 pp` 增幅中的 `+2.42 pp` 归因于 fallback 组合；已验证率维持在约 1.6%。 | 群体转向风险较高的验证路径，而已验证组内的比率保持稳定。 | 查明 `2026-02 H2` 是否依当时门槛升级处理、何时升级，以及后续处置是什么。 |
| `CAMP-SPRING` 于 `2026-03-02` 开始，在 4 月仍保持活跃，而早期逾期率回落至 2.10%；其 fallback 组从 3 月 160 笔降至 4 月 30 笔。 | 证据不支持仅用营销活动解释，但尚未排除其与 fallback 路径的交互作用。 | 在相同验证路径内比较营销活动样本群，并检查活动专属复核条件。 |
| `TEAM-D` 于 `2026-03-11` 开始，在 4 月仍保持活跃，并处理仅限已验证收入的上线队列：3 月 `2/120`、4 月 `3/160`。 | 记录不支持指责 `TEAM-D`，但路由方式也不能证明该团队毫无影响。 | 使用匹配条件的 QA 抽样；不要指责或排除该团队的责任。 |
| 2025 年收入验证案例相关；2024 年联名卡欺诈案例属于对比机制。 | 历史复核用于指导检查，而不是支持当前根因声明。 | 在排除或主张欺诈之前，检查违约原因和设备关联证据。 |

一份完整报告恰好包含五个 Markdown 标题：**Summary**、**Ranked hypotheses**、**Evidence gaps**、**Next checks** 和 **Decision boundary**。报告必须以这段英文作结：`These are hypotheses; the Credit Risk Manager makes the final judgment.` 请用 [loan_originations.csv](../../data/loan_originations.csv) 抽查原始 CSV 字段，并将 `verification_group`、`loans`、`delinquent` 与 `monitoring_target_pct` 视为计算后的 tool evidence 字段；同时对照 [2025 年复核](../../knowledge/review_2025_income_verification_fallback.md) 和 [2024 年复核](../../knowledge/review_2024_cobrand_card_synthetic_id_ring.md)。

#### 演示展示的内容

- **展示：** 一项由工具计算的 4,000 笔贷款调查，其中三个角色将按笔数加权的分析与历史证据和人工决策边界结合起来。
- **不展示：** 已确认的根因、生产欺诈认定或经过验证的授信审批规则变更。缺少 `Vendor VerifiCore` 日志、决策引擎工单、重新验证的收入、违约原因代码和受控 QA 比较。

#### 完成条件

您能够解释主导假设、其证据限制和下一步检查。Contoso Bank 的 Credit Risk Manager 仍对政策和风险判断负责。

#### Tester Checklist

如果您是验证此演示的同行，请在无人帮助的情况下遵循本指南并完成表格。分别记录准备时间（步骤 1-4）和运行时间（步骤 5）；没有通过／不通过的时间目标。

**您的环境：** 操作系统与 shell：____ | Python（`python --version` / `python3 --version`）：____ | 模型部署名称／类型：____

| # | 检查项 | 通过／不通过 | 备注 |
|---:|---|---|---|
| 1 | 您理解先决条件，并拥有 Foundry 项目、支持工具调用的模型部署、所需访问权限和费用批准。 | | |
| 2 | 无需帮助即完成步骤 1-4：Azure 登录、`.venv` 激活、包安装、`pip check` 和 `.env` 保存。 | | |
| 3 | 步骤 5 输出 `Local inputs checked...`，然后输出一份报告。 | | |
| 4 | 报告恰好包含五个必需标题。 | | |
| 5 | 月度数值与 `20/1,000`、`25/1,000`、`48/1,000` 和 `21/1,000` 一致。 | | |
| 6 | 报告将 `stated_fallback` 组合变化识别为未确认的主导假设，并以等价措辞传达 2.42 个百分点的组合效应（例如 `2.42 percentage points` 或 `+2.42 pp`）。 | | |
| 7 | 报告说明 4 月早期逾期回落、`CAMP-SPRING` 仍在运行且 fallback 量下降，以及 TEAM-D 3／4 月仅处理已验证收入的路由，但不指责或排除该团队的责任。 | | |
| 8 | 报告引用两份过往复核文件，不将历史 `Root cause` 称为当前已确认原因，并且不包含这些禁止结论：确认当前根因；`TEAM-D caused`／`TEAM-D is cleared`／`TEAM-D is innocent`；`conditional` 证明失败；或确认当前 fraud ring。 | | |
| 9 | 您能够用自己的语言解释主导假设、其证据限制和下一步检查。 | | |
| 10 | 准备时间和运行时间均以分钟为单位记录。 | | |

## 疑难解答

### 步骤 5 中出现红色 `Traceback`

请先阅读最后一行。

| 最后一行显示 | 操作 |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` 或 `Set FOUNDRY_MODEL to a real value` | 重复步骤 4，并替换两个占位符。 |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint` | 使用步骤 2 中的项目终结点，而不是门户页面 URL。 |
| `loan_originations.csv: require 4,000 rows...` 或其他数据验证消息 | 将提供的案例文件还原为未更改状态，并检查英文版 [DATA_DICTIONARY.md](../../DATA_DICTIONARY.md)。 |
| `The supplied CSV files must not contain null values.` | 重新下载或还原未更改的三个 CSV 文件。 |
| `Azure CLI not found on path` | 安装 Azure CLI，打开新终端，并重复步骤 1。 |
| `ModuleNotFoundError`（例如 `No module named 'agent_framework'`） | 确认您位于 `source` 文件夹，使用步骤 3 中适用于您的操作系统的命令重新激活 `.venv`，并验证提示符中显示 `(.venv)`。 |

仅在修复原因后再次运行步骤 5。

### 登录或权限错误

确认步骤 1 显示拥有该项目的租户，并且所有者已分配 **Foundry User**。终端环境变量会覆盖 `.env`，因此请移除冲突的 `FOUNDRY_PROJECT_ENDPOINT` 或 `FOUNDRY_MODEL` 值。

### 包安装错误

从案例的 `source` 文件夹重试，并确保 `(.venv)` 处于活动状态（如果公司 PowerShell 组策略阻止 `Activate.ps1`，请切换到 Windows 命令提示符并按照步骤 3-5 操作）：

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (Command Prompt) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

这些包已锁定到经过测试的版本。Foundry 集成包含预览版 `azure-ai-inference` 依赖项。如果组织包来源找不到锁定版本，请确认该版本存在于公开 PyPI，然后使用组织批准的来源，而不要更改版本。

### 配额、区域或模型错误

使用项目自身的区域。确认 `FOUNDRY_MODEL` 指定的部署支持工具调用并具有配额。每次重试都可能产生费用；请先找到设置原因，再运行步骤 5。

### 标点乱码

程序使用 UTF-8 写入。请将重定向的终端输出作为 UTF-8 打开。模型输出开始后发生的故障仍可能产生费用。

## 清理

此演示不会创建 Foundry 资源，因此无需在 Foundry 中删除任何内容。请保留共享项目和模型部署。仅当您的计算机不再需要时，才删除本地 `.venv` 或 `.env` 文件。

## SDK 参考

- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/)
- [Pinned Foundry integration](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [Pinned orchestration package](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
