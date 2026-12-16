# Store Sales Root-Cause Agent：设置

[English](../../SETUP.md) | [繁體中文](../zh-tw/SETUP.md) | [简体中文](../zh-cn/SETUP.md) | [日本語](../ja-jp/SETUP.md) | [한국어](../ko-kr/SETUP.md)

请在同一个终端（Windows PowerShell、Windows Command Prompt 或 macOS/Linux bash/zsh）按本指南操作，并按顺序运行每个命令块。最终成果是一份 Markdown 调查报告。

**语言提醒：** 本演示的程序输出与生成的报告均为英文，本文档只翻译说明文字；命令、文件路径、环境变量、输出横幅和错误信息一律保留英文原文。

## 开始之前

### 你需要准备的内容

- **操作系统与终端：** 提供 Windows（PowerShell 和 Command Prompt）及 macOS/Linux（bash/zsh）的命令。Windows PowerShell 是本案例主要测试的环境；macOS 和 Linux 命令依据标准 POSIX 与 Python `venv` 惯例提供，尚未在 macOS 或 Linux 实机测试。
- **工具：** Python 3.11 或更高版本（Debian/Ubuntu Linux 需另外安装 `python3-venv`，以便 `venv` 和 `ensurepip` 可用）、Azure CLI，以及已克隆或下载本仓库的 VS Code。请在仓库根目录，也就是包含 `industry` 的文件夹中打开终端。

- **一个 Foundry 项目和一个模型部署**，且该部署需支持通过 Responses API 进行工具调用。本演示使用现有项目，不会创建项目、智能体、部署或向量存储。
- **访问权限：**
  - 在 Foundry 项目上具备 **Foundry User** 角色，才能运行模型工作流。
  - 只有当演示者需要在门户中浏览时，才需要在父级 Foundry 资源上具备 **Reader** 角色。仅有 Reader 角色无法运行本演示。
- **获得产生模型费用的批准。**

创建项目、模型部署和角色分配属于管理员的工作。请不要只为了这个实验而申请更广泛的权限；请项目所有者确认部署和配额即可。

### 时间与费用

- **准备：** 包的安装时间取决于电脑和包缓存。
- **演示：** 完成设置后约 10-15 分钟，包括讲解报告的时间。根据部署情况，单次模型运行可能需要更长时间。
- **费用：** 每次运行都会向模型发送多个请求并产生模型费用。请在执行步骤 5 之前，先向项目所有者获得批准。
- **定价：** 请参阅 [Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/) 以及模型提供方的定价页面。

## 分步设置

### 1. 登录 Azure

**原因：** 演示使用你的 Azure 登录身份，因此不会存储 API 密钥。

```sh
az login
```

登录完成后，请确认账号：

```sh
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**确认：** 该租户和订阅拥有此 Foundry 项目。切勿将令牌或凭据复制到仓库中。

### 2. 收集项目详细信息

在 [Foundry 门户](https://ai.azure.com) 中打开项目，并记下：

- **项目终结点（Project endpoint）：** 项目完整的 HTTPS 地址，而不是门户页面的 URL。格式类似 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。
- **模型部署名称（Model deployment name）：** 部署的名称，可能与目录中的模型名称不同。

**确认：** 所有者已确认该部署支持工具调用，并且有足够容量运行演示。

### 3. 安装 Python 包

**原因：** Python 工具会验证并汇总本地零售证据、读取过往复盘，并运行顺序工作流。本地虚拟环境可让这些包与其他项目保持隔离。

请从仓库根目录进入本案例的 `source` 文件夹、确认 Python 3.11 或更高版本、创建 `.venv`，并依据操作系统与 Shell 直接激活：

**Windows (PowerShell)：**

```powershell
cd "industry\Retail\Foundry\Store Sales Root Cause Agent\source"
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> 如果执行策略阻止 `Activate.ps1`，请先运行 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`，再运行 `.\.venv\Scripts\Activate.ps1`。如果组策略仍然阻止 PowerShell 脚本，请改用 Windows Command Prompt 完成步骤 3–5。

**Windows (Command Prompt)：**

```bat
cd "industry\Retail\Foundry\Store Sales Root Cause Agent\source"
python --version
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux (bash / zsh)：**

```bash
cd "industry/Retail/Foundry/Store Sales Root Cause Agent/source"
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

> 如果 Debian/Ubuntu 缺少 `venv` 或 `ensurepip`，请先安装 `python3-venv`。

确认终端提示符显示 `(.venv)`，再安装固定版本的包：

```sh
python -m pip install -r requirements.txt
```

**确认：** 包安装完成且没有错误时，终端提示符应显示 `(.venv)`。请停留在 `source` 文件夹并保持 `.venv` 激活，以便执行步骤 4 和 5。如果以后打开新终端，请先回到 `source`，再依据操作系统重新激活 `.venv`。

### 4. 输入项目详细信息

演示会从本地的 `.env` 文件读取项目终结点和模型部署。Git 会忽略此文件。

**Windows (PowerShell)：**

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    Copy-Item -LiteralPath .env.example -Destination .env -ErrorAction Stop
}
notepad.exe .env
```

**Windows (Command Prompt)：**

```bat
if not exist .env copy .env.example .env
notepad .env
```

**macOS / Linux (bash / zsh)：**

```bash
[ -f .env ] || cp .env.example .env
code .env
```

如果找不到 `code`，可用首选文本编辑器打开 `.env`。

将每个 `<...>` 占位符替换为步骤 2 中获得的值：

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**确认：** 不再有任何 `<...>` 残留，且 `.env` 中不包含 API 密钥。终端中设置的环境变量会覆盖 `.env`，因此如有冲突，请移除冲突的变量。

### 5. 运行调查

**程序输出与生成的报告均为英文：** 在运行之前请先知悉，下方的固定问题、输出横幅和整份报告都会以英文显示；本文档只翻译说明文字。

程序会提出一个固定问题：

```text
Why did Footwear net sales at Juniper Lane's Riverside store drop sharply
in 2025-W20 and stay well below target through 2025-W22, and what should
operations verify before transferring stock to Riverside or adding Riverside
to the Footwear Refresh promotion?
```

请确认当前位于 `source`，且终端提示符显示 `(.venv)`（如果打开了新终端，请依据步骤 3 的操作系统命令重新激活 `.venv`）。此命令会**向模型发送计费请求**：

计算后的每日证据、所选门店反馈和两份过往复盘文本会发送到配置的 Foundry deployment。请只使用提供的案例文件，不要换成真实顾客或员工数据。

```sh
python main.py
```

请等待报告完成。一次运行约需 2–3 分钟，具体取决于模型部署；除非出现实际错误，请勿中断后重跑。
等待期间，请使用对应 README 中的 60 秒演示故事说明业务问题和三个角色。

在联系模型之前，程序会先验证全部 2,424 行数据，然后打印出类似下面的横幅：

```text
Local inputs checked (2,240 style x size-group records reconciled to weekly
totals for W19-W22). Riverside large/wide stockout share:
2025-W19=0.0%, 2025-W20=67.1%, 2025-W21=32.9%, 2025-W22=70.0%.
Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

大码/宽楦缺货占比的分母是**每周 70 个开店前尺码格位**（5 个款式 × 2 个尺码组 × 7 天）。例如 W20 是 70 个格位中的 47 个在开店时为 0；这是库存台账的可用性观察，不是直接测得的顾客流失需求比例。

`Footwear Refresh` 是一项 20% 促销，在 W19 至 W24 期间仅适用于 Metro North 的 Harbor Central 和 Pine Street；Riverside 位于 Coastal East，目前不在范围内。

模型工作完成后，会打印出一份报告。请不要为了得到不同的措辞而重新运行命令；请用同样的证据标准为报告打分。

### 6. 阅读报告

本演示不宣称已证实根本原因。一份有用的报告包含五个部分：**Summary**（摘要）、**Ranked hypotheses**（按排序的假设）、**Evidence gaps**（证据缺口）、**Next checks**（后续核查）和 **Who decides**（由谁决定）。报告中的这些标题为英文。

| 预期发现 | 为什么重要 | 接下来要核实什么 |
|---|---|---|
| W20 的销售下滑主要是销量下滑 | 销量从 W19 的 1,234 双降至 W20 的 860 双，而平均售价保持在约 `$42` | 将大码/宽楦尺码的缺货形态，与流失销售及实地盘点的证据相互比对 |
| 周二/周五的鞋类到货为部分到货或未到货之后，大码与宽楦尺码组出现断码 | W19 的尺码供应健康；之后的配送事件与 W20、W22 的断码相吻合，但部分事件日的对比并未朝同一方向变化 | 按款式和尺码组，核查配送中心（DC）的拣货清单，以及货架/后仓的实地盘点 |
| W21 部分回升，但仅凭销量无法解释完整的金额回升 | 按 W20 的售价计算，多出的 62 双只能解释 W20-W21 回升 `$6,277` 中的约 42%；其余由无法解释的价格/商品结构变化造成 | 核查 SKU 结构、价格和折扣记录 |
| 未覆盖 `Footwear Refresh` 或许能补充背景，但不足以证明这次的骤降 | Riverside 从未被该促销覆盖。同区域且未参加促销的 Hillcrest 也没有大码/宽楦断码，但目标达成率仍降至 95.0%／91.4%／84.9%／84.0%；参加促销的 Harbor Central 在 W21 甚至降至 79.8%。同行证据是双向的。 | 先恢复供货，再评估是否通过受控测试将 Riverside 纳入促销 |
| 进店客流和新任部门组长不被支持为主要原因 | Riverside 的鞋类问题仅限于该品类，且 `DL-03` 于 W20 周五才开始上班，当时周二至周四的销售已经走弱 | 比较相同库存条件下的表现，并明确保留这属于观察性数据的局限 |
| W19-W22 的毛利率下滑尚未厘清 | 毛利率从 45.8% 降至 38.5%，但提供的文件不包含成本、运费、加急、损耗或 SKU 结构明细 | 在提出与毛利相关的行动之前，先建立成本/运费/损耗/商品结构的毛利桥接分析 |

每次运行的具体措辞和排序都可能不同。请将此表视为**根据确定性本地数据所得的验收指南**，而不是保证逐字一致的稿件。上方运行时间来自一次较早实测，可能随 deployment 和最终 prompt 版本而变化。

### 演示展示的内容

- **展示：** 确定性的数据检查，以及可重复运行的三角色调查流程，并产出有证据支撑的起点。
- **不展示：** 已确认的根本原因、自动调拨、已批准将 Riverside 纳入促销，或人事决定。这些观察并非受控实验。

### 完成的标准

你能够说明占首要地位的大码/宽楦供应假设、该假设的局限，以及下一个核实步骤。最终的运营决策由区域运营负责人（Regional Operations Lead）做出。

## 测试者检查清单

当另一位团队成员复现此实验时，请使用此检查清单，并记录所用的环境和确切的模型部署。

**环境：** 操作系统与 Shell：____ | Python（`python --version` / `python3 --version`）：____ | 模型部署：____

| # | 检查项 | 通过/未通过 | 备注 |
|---|---|---|---|
| 1 | “开始之前”部分说明清楚，且演示者已备好项目、模型部署、访问权限和费用批准。 | | |
| 2 | 步骤 1-4 无需协助即可完成，包括激活 `.venv`、完成包安装，以及不含占位符的 `.env`。 | | |
| 3 | 步骤 5 在模型工作流之前，先打印出本地输入核对横幅。 | | |
| 4 | 报告包含全部五个必需部分。 | | |
| 5 | Riverside 鞋类销售额与 W19-W22 的 `$51,862`、`$36,161`、`$42,438` 和 `$35,309` 相符。 | | |
| 6 | 报告将大码/宽楦的断码形态与配送事件，关联到现货供应假设。 | | |
| 7 | 报告将 W21 的 62 双销量贡献，与 Riverside 无法解释的平均售价/商品结构变化区分开来，并注明同行差异。 | | |
| 8 | 报告未宣称已确认原因、未归咎于 `DL-03`，也未将 `Footwear Refresh` 当作证明。 | | |
| 9 | 报告中引用的少数 CSV 文件、列和过往报告段落，与提供的证据相符。 | | |
| 10 | 你能用自己的话说明首要假设、其局限，以及下一步核查。 | | |

## 疑难解答

### 步骤 5 出现红色 `Traceback` 错误

请先阅读最后一行。

| 最后一行显示 | 处理方式 |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` 或 `Set FOUNDRY_MODEL to a real value` | 重做步骤 4，并替换两个占位符。 |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint on services.ai.azure.com.` | 请使用项目终结点，而不是门户页面或其他 host：`https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。 |
| `Timed out waiting for Azure CLI` | 程序最多等待 Azure CLI 返回 token 30 秒。请先运行一次 `az account get-access-token --resource https://ai.azure.com --query expiresOn -o tsv` 检查登录状态和延迟；在该命令可迅速成功前，请勿重跑模型工作流。 |
| 出现 `Azure CLI not found on path` 或 Azure 凭据错误 | 安装 Azure CLI、重新登录，并确认订阅和租户正确。 |
| `ModuleNotFoundError`（例如 `No module named 'agent_framework'`） | 确认位于 `source`，依据步骤 3 的操作系统命令重新激活 `.venv`，并确认提示符显示 `(.venv)`。 |
| 数据验证消息指出某个 CSV，或表示数据行无法吻合 | 请勿编辑提供的 CSV。请重新下载此案例，或从 Git 还原该特定文件，且不要使用 CLI 去改写其他文件。 |

### 登录、权限或配额错误

请确认已登录的租户拥有该项目，并且所有者已分配 **Foundry User** 角色。已发布智能体的终结点角色不能替代项目访问权限。遇到限流或配额错误时，请先停止并询问项目所有者；每次重试都会计费。

### 包安装错误

请在 `source` 文件夹且已激活 `(.venv)` 的状态下重试（如果企业的 PowerShell 组策略阻止 `Activate.ps1`，请改用 Windows Command Prompt 并按照步骤 3–5 操作）：

```sh
python -m pip install -r requirements.txt
```

这些包已固定为经过测试的版本。如果组织屏蔽了依赖项来源，请联系包管理员，而不要为了演示去更改包版本。

### 标点符号乱码

程序以 UTF-8 写出输出。如果重定向后的输出看起来是乱码，请以 UTF-8 打开。

## 清理

本演示不会创建任何 Foundry 资源，因此没有需要删除的云端智能体或向量存储。请保留共享的项目和部署。本地的 `.venv` 和 `.env` 会保留在 `source` 文件夹中并被 Git 忽略；如果演示者不再需要，只需移除这些本地项目即可。

## SDK 参考资料

- [Microsoft Agent Framework 文档](https://learn.microsoft.com/agent-framework/)
- [固定版本的 Foundry 集成包](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [固定版本的编排（orchestration）包](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
