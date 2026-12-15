# Credit Delinquency Root-Cause Agent：セットアップ

[English](../../SETUP.md) | [繁體中文（台灣）](../zh-tw/SETUP.md) | [简体中文](../zh-cn/SETUP.md) | [日本語](../ja-jp/SETUP.md) | [한국어](../ko-kr/SETUP.md)

1 つのターミナル（Windows PowerShell、Windows コマンド プロンプト、または macOS/Linux bash/zsh）で、このガイドの各コマンド ブロックを順番に実行してください。最後まで完了すると、調査を実行してレポートを確認できています。

## 開始する前に

### 必要なもの

- **オペレーティング システムとターミナル：** Windows（PowerShell およびコマンド プロンプト）と macOS/Linux（bash/zsh）用のコマンドを用意しています。このケースで主にテスト済みの環境は Windows PowerShell です。macOS と Linux のコマンドは、標準的な POSIX と Python の `venv` 規約に従っていますが、macOS または Linux での実動テストは行っていません。
- **ツール：** Python 3.11 以降（Debian/Ubuntu Linux では、`venv` と `ensurepip` を利用できるように `python3-venv` もインストールしてください）、Azure CLI、およびこのリポジトリを複製またはダウンロード済みの VS Code。`industry` が含まれるフォルダーであるリポジトリ ルートでターミナルを開いてください。
- **Foundry プロジェクトとモデル デプロイ：** Responses API を介したツール呼び出しをサポートしている必要があります。このデモは既存モデルを呼び出し、プロジェクト、デプロイ、公開済み agent は作成しません。必要に応じて、[Set up Microsoft Foundry resources](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources)、[Create a project](https://learn.microsoft.com/en-us/azure/foundry/how-to/create-projects)、[Deploy models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/create-model-deployments) を参照してください。
- **プロジェクト所有者が割り当てたアクセス権：**
  - デモを実行するための、プロジェクトに対する **Foundry User**。
  - ポータルでも参照する必要がある場合にのみ必要な、親 Foundry リソースに対する **Reader**。Reader のみではこのデモを実行できません。
  - 請求コストを確認する場合に必要な、対象範囲に対する **Cost Management Reader**。
- **モデル料金の発生に対する承認。**

プロジェクトの作成、モデルのデプロイ、ロールの割り当ては管理者の作業です。所有者が管理する権限エラーを回避するために、より広いアクセス権を要求しないでください。[Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry) と [SDK prerequisites](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview#prerequisites) を参照してください。

### 時間とコスト

- **セットアップ：** 環境準備とパッケージ インストールに必要な時間は、コンピューターとパッケージ ソースによって異なります。
- **実行時間：** プログラムは、まず 4,000 行のローカル融資データを検証してから、複数のリクエストをモデルに送信します。実行時間はデプロイとリージョンに依存します。
- **料金：** 各実行で請求対象のリクエストがモデルに送信されます。手順 5 の前に承認を得てください。
- **コスト：** このケースの実コストは測定されていません。[Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/) と [Foundry cost management](https://learn.microsoft.com/en-us/azure/foundry/concepts/manage-costs) を確認してください。

## 手順別セットアップ

### 1. Azure にサインインする

**理由：** このデモは Azure サインインを使用し、API キーは使用しません。

```sh
az login
```

アカウントを確認します。

```sh
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**確認：** テナントとサブスクリプションが Foundry プロジェクトを所有していることを確認します。トークンや資格情報をこのリポジトリにコピーしないでください。

### 2. プロジェクト情報を収集する

**理由：** プログラムにはプロジェクト エンドポイントとデプロイ名が必要です。

[Foundry portal](https://ai.azure.com) でプロジェクトを開き、次の情報をメモします。

- **プロジェクト エンドポイント：** ポータル ページの URL ではなく、完全な HTTPS プロジェクト エンドポイント。`https://<resource-name>.services.ai.azure.com/api/projects/<project-name>` のような形式です。
- **モデル デプロイ名：** デプロイ名。モデル カタログ名とは異なる場合があります。

必要に応じて、[Get your project connection details](https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources#get-your-project-connection-details) を参照してください。

**確認：** 所有者が、デプロイが Responses API を介したツール呼び出しをサポートし、デモ用のクォータがあることを確認済みであること。

### 3. Python パッケージをインストールする

**理由：** Python ツールは、4,000 件の合成融資を検証および集計し、2 件の過去レビューを読み、シーケンシャル ワークフローを実行します。ローカルの仮想環境により、これらのパッケージを他のプロジェクトから分離できます。

リポジトリ ルートから、このケースの `source` フォルダーに移動し、Python 3.11 以降であることを確認して `.venv` を作成し、OS とシェルに対応するブロックを使用して直接アクティブ化します。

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

> 実行ポリシーにより PowerShell が `Activate.ps1` をブロックする場合は、現在のターミナル セッションだけスクリプトを許可してから、アクティブ化を再実行します。
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> .\.venv\Scripts\Activate.ps1
> ```
>
> 企業のグループ ポリシーにより PowerShell スクリプトが引き続きブロックされる場合は、**Windows コマンド プロンプト**を開き、手順 3 から 5 について **Windows (Command Prompt)** のブロックに従ってください。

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

> Debian/Ubuntu Linux で `python3 -m venv .venv` を実行した際に `venv` または `ensurepip` が見つからないと報告された場合は、先に対応する `python3-venv` パッケージをインストールしてから、`source` フォルダーのまま `python3 -m venv .venv && source .venv/bin/activate` を実行するか、リポジトリ ルートに戻ってブロック全体を再実行してください。

ターミナル プロンプトに `(.venv)` と表示されることを確認してから、固定バージョンのパッケージをインストールして確認します。

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (Command Prompt) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

**確認：** ターミナル プロンプトに `(.venv)` と表示され、最終行に **No broken requirements found.** と表示されます。手順 4 と 5 では、`.venv` をアクティブにしたまま `source` フォルダーに留まってください。後で新しいターミナルを開いた場合は、`source` に戻り、手順 5 の前にお使いの OS に対応するアクティブ化コマンドを再実行してください。

### 4. プロジェクト情報を入力する

**理由：** デモは、Git で無視されるローカルの `.env` ファイルからプロジェクト エンドポイントとモデル デプロイを読み取ります。

`.env` がまだ存在しない場合は作成してから開きます。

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

`code` が `PATH` にない場合は、任意のテキスト エディターで `.env` を開きます。両方の `<...>` プレースホルダーを置き換え、保存してエディターを閉じます。

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**確認：** `<...>` が残っておらず、ファイルに API キーが含まれていないこと。ターミナルで既に設定されている環境変数は `.env` より優先されるため、競合する値を削除します。

### 5. 調査を実行する

**理由：** プログラムはローカル ファイルを検証し、証拠を計算し、2 件の過去レビューを読み、モデルに 1 つの調査レポートを作成させます。

モデルには次の固定質問が送信されます。

```text
Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?
```

`source` フォルダーにいること、およびターミナル プロンプトに `(.venv)` と表示されていることを確認します（新しいターミナルを開いた場合は、手順 3 の OS コマンドを使用して `.venv` を再度アクティブ化してください）。このコマンドは**請求対象のモデル リクエスト**を送信します。

```sh
python main.py
```

実行時には、コンパクトなツール証拠と 2 件の過去レビューが Foundry モデルに送信されます。4,000 件の生の融資行すべては送信されません。

**確認：** プログラムに次の内容が表示されます。

```text
Local inputs checked. Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

3 つのロールが順番に実行されます。レポートが表示されたら、コマンドを再実行せずに手順 6 へ進みます。赤い `Traceback` が表示された場合は、下記の「トラブルシューティング」を参照してください。

### 6. レポートを読む

**理由：** 証拠が支持する内容、支持しない内容、および Contoso Bank が次に確認すべき内容を説明できる場合にのみ、レポートは有用です。

まず、月次の早期延滞率を確認します：`2026-01 2.00% (20/1,000)`、`2026-02 2.50% (25/1,000)`、`2026-03 4.80% (48/1,000)`、`2026-04 2.10% (21/1,000)`。文言と順序は異なっていてもかまいませんが、件数と率は一致する必要があります。

| 信頼できるレポートで想定される結果 | 意味 | 次に確認する内容 |
|---|---|---|
| `stated_fallback` の割合が `2026-02 H2` に 16.0% まで上昇し、`2026-03` に 38.0% に達した。 | 検証 fallback は主要な調査仮説ですが、証明された原因ではありません。CSV には 2.5% の早期延滞目標があり、現行の 10% 全行 fallback しきい値は含まれていません。 | 意思決定エンジンの変更チケット、`Vendor VerifiCore` のタイムアウト／fail-open ログ、サンプル所得の再検証、2025 年履歴の 10% 参照線と現行しきい値の違いを確認します。 |
| 1 月から 3 月の率と構成の分解では、`+2.80 pp` の増加のうち `+2.42 pp` が fallback の構成に起因するとされています。検証済み融資の率は約 1.6% を維持しています。 | 母集団がリスクの高い検証経路へシフトした一方、検証済みグループ内の率は安定していました。 | `2026-02 H2` が当時のしきい値に基づきエスカレーションされたか、いつ行われたか、その後どう対応されたかを確認します。 |
| `CAMP-SPRING` は `2026-03-02` に開始され、早期延滞が 2.10% まで回復した 4 月も継続し、fallback コホートは 3 月 160 件から 4 月 30 件へ減少しました。 | 証拠はキャンペーンだけの説明を支持せず、fallback 経路との相互作用も排除していません。 | 同じ検証経路内でキャンペーン コホートを比較し、キャンペーン固有の review 条件も確認します。 |
| `TEAM-D` は `2026-03-11` に開始し、4 月も活動を続け、検証済み所得のみのオンボーディング キューを処理しました：3 月 `2/120`、4 月 `3/160`。 | 記録は `TEAM-D` を非難することを支持していませんが、ルーティングもチームに影響がなかったことを証明しません。 | 条件を合わせた QA サンプリングを行い、チームを非難したり無関係だと断定したりしません。 |
| 2025 年の所得確認ケースは関連し、2024 年のコブランド カード詐欺ケースは対照的なメカニズムです。 | 過去レビューは確認事項を導くものであり、現在の根本原因を主張するものではありません。 | 詐欺を除外または主張する前に、デフォルト理由とデバイスの関連性に関する証拠を確認します。 |

完全なレポートには、**Summary**、**Ranked hypotheses**、**Evidence gaps**、**Next checks**、**Decision boundary** の 5 つの Markdown 見出しだけが含まれます。レポートは次の英語の文で終了する必要があります：`These are hypotheses; the Credit Risk Manager makes the final judgment.` [loan_originations.csv](../../data/loan_originations.csv) では生の CSV フィールドを確認し、`verification_group`、`loans`、`delinquent`、`monitoring_target_pct` は計算済み tool evidence フィールドとして扱います。[2025 年のレビュー](../../knowledge/review_2025_income_verification_fallback.md) と [2024 年のレビュー](../../knowledge/review_2024_cobrand_card_synthetic_id_ring.md) も照合してください。

#### このデモで示すもの

- **示すもの：** 4,000 件の融資についてツールで計算した調査。3 つのロールが、件数加重分析、過去の証拠、人間による意思決定の境界を組み合わせます。
- **示さないもの：** 確認済みの根本原因、本番の詐欺判定、または検証済みの与信審査ルール変更。`Vendor VerifiCore` ログ、意思決定エンジンのチケット、再検証済み所得、デフォルト理由コード、統制された QA 比較は含まれていません。

#### 完了条件

主要仮説、その証拠上の限界、次の確認事項を説明できること。Contoso Bank の Credit Risk Manager は、引き続きポリシーとリスク判断を担当します。

#### Tester Checklist

このデモを確認するチームメイトは、支援なしでこのガイドに従い、表を完成させてください。準備時間（手順 1-4）と実行時間（手順 5）を別々に記録してください。合否の時間目標はありません。

**使用環境：** OS とシェル：____ | Python（`python --version` / `python3 --version`）：____ | モデル デプロイ名／種類：____

| # | 確認 | 合格／不合格 | メモ |
|---:|---|---|---|
| 1 | 前提条件を理解し、Foundry プロジェクト、ツール呼び出し可能なモデル デプロイ、必要なアクセス権、料金発生の承認がある。 | | |
| 2 | 支援なしで手順 1-4 を完了した：Azure サインイン、`.venv` のアクティブ化、パッケージ インストール、`pip check`、`.env` の保存。 | | |
| 3 | 手順 5 で `Local inputs checked...` に続いて 1 つのレポートが出力された。 | | |
| 4 | レポートに必要な 5 つの見出しが正確に含まれる。 | | |
| 5 | 月次値が `20/1,000`、`25/1,000`、`48/1,000`、`21/1,000` と一致する。 | | |
| 6 | レポートが `stated_fallback` の構成シフトを未確認の主要仮説として扱い、構成効果 2.42 percentage points を同等表現（`2.42 percentage points` または `+2.42 pp`）で示している。 | | |
| 7 | 4 月の早期延滞回復、`CAMP-SPRING` 継続と fallback 件数減少、TEAM-D の 3／4 月における検証済み所得のみのルーティングを、チームを非難または無関係だと断定せずに説明している。 | | |
| 8 | 両方の過去レビュー ファイルを引用し、過去の `Root cause` を現在確認された原因とせず、次の禁止結論を含まない：現在の根本原因の確定、`TEAM-D caused`／`TEAM-D is cleared`／`TEAM-D is innocent`、`conditional` が失敗を証明、現行 fraud ring の確認。 | | |
| 9 | 主要仮説、その証拠上の限界、次の確認事項を自分の言葉で説明できる。 | | |
| 10 | 準備時間と実行時間を分単位で記録した。 | | |

## トラブルシューティング

### 手順 5 で赤い `Traceback` が表示される

最初に最後の行を確認してください。

| 最終行の内容 | 対処 |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` または `Set FOUNDRY_MODEL to a real value` | 手順 4 を繰り返し、両方のプレースホルダーを置き換えます。 |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint` | ポータル ページの URL ではなく、手順 2 のプロジェクト エンドポイントを使用します。 |
| `loan_originations.csv: require 4,000 rows...` または別のデータ検証メッセージ | 提供されたケース ファイルを変更前の状態へ復元し、英語版の [DATA_DICTIONARY.md](../../DATA_DICTIONARY.md) を確認します。 |
| `The supplied CSV files must not contain null values.` | 3 つの CSV ファイルを再ダウンロードするか、変更前の状態へ復元します。 |
| `Azure CLI not found on path` | Azure CLI をインストールし、新しいターミナルを開いて手順 1 を繰り返します。 |
| `ModuleNotFoundError`（例：`No module named 'agent_framework'`） | `source` にいることを確認し、手順 3 の OS コマンドを使用して `.venv` を再度アクティブ化し、プロンプトに `(.venv)` と表示されることを確認します。 |

原因を修正した後にのみ、手順 5 を再実行します。

### サインインまたはアクセス許可のエラー

手順 1 にプロジェクトを所有するテナントが表示され、所有者が **Foundry User** を割り当てたことを確認します。ターミナルの環境変数は `.env` より優先されるため、競合する `FOUNDRY_PROJECT_ENDPOINT` または `FOUNDRY_MODEL` の値を削除します。

### パッケージ インストール エラー

`source` フォルダーで `(.venv)` をアクティブにしてから再試行します（企業の PowerShell グループ ポリシーにより `Activate.ps1` がブロックされる場合は、Windows コマンド プロンプトに切り替えて手順 3 から 5 に従います）。

**Windows (PowerShell):**

```powershell
python -m pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) { python -m pip check }
```

**Windows (Command Prompt) / macOS / Linux (bash / zsh):**

```bash
python -m pip install -r requirements.txt && python -m pip check
```

パッケージはテスト済みバージョンに固定されています。Foundry 統合にはプレビュー版の `azure-ai-inference` 依存関係が含まれます。組織のパッケージ ソースで固定バージョンが見つからない場合は、そのバージョンが公開 PyPI に存在することを確認し、バージョンを変更せず、組織が承認したソースを使用してください。

### クォータ、リージョン、またはモデルのエラー

プロジェクト自身のリージョンを使用します。`FOUNDRY_MODEL` で指定したデプロイがツール呼び出しをサポートし、クォータがあることを確認します。再試行ごとに料金が発生する可能性があるため、手順 5 を再実行する前にセットアップの原因を特定してください。

### 文字化け

プログラムは UTF-8 で書き込みます。リダイレクトしたターミナル出力は UTF-8 として開いてください。モデル出力の開始後に失敗した場合でも、料金が発生することがあります。

## クリーンアップ

このデモは Foundry リソースを作成しないため、Foundry で削除するものはありません。共有プロジェクトとモデル デプロイはそのまま残してください。コンピューターで不要になった場合にのみ、ローカルの `.venv` または `.env` ファイルを削除します。

## SDK リファレンス

- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/)
- [Pinned Foundry integration](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [Pinned orchestration package](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
