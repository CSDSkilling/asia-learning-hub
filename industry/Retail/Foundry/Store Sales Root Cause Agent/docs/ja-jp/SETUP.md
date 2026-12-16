# 店舗売上・根本原因分析エージェント：セットアップガイド

[English](../../SETUP.md) | [繁體中文](../zh-tw/SETUP.md) | [简体中文](../zh-cn/SETUP.md) | [日本語](../ja-jp/SETUP.md) | [한국어](../ko-kr/SETUP.md)

1 つのターミナル（Windows PowerShell、Windows コマンド プロンプト、または macOS/Linux bash/zsh）で、このガイドの各コマンドブロックを順番に実行してください。最終的に、Markdown 形式の調査レポートが 1 通出力されます。

## 始める前に

### 必要な環境と前提条件

- **オペレーティング システムとターミナル：** Windows（PowerShell およびコマンド プロンプト）と macOS/Linux（bash/zsh）用のコマンドを用意しています。このデモでは Windows PowerShell を主なテスト環境としています。macOS と Linux のコマンドは標準的な POSIX と Python の `venv` 慣例に従っていますが、macOS または Linux で実機テストはしていません。
- **ツール：** Python 3.11 以降（Debian/Ubuntu Linux では、`venv` と `ensurepip` を利用できるように `python3-venv` をインストールしてください）、Azure CLI、および本リポジトリをクローンまたはダウンロードした VS Code。リポジトリのルート（`asia-learning-hub` フォルダー）でターミナルを開き、すべてのステップをそのターミナルで実行してください。
- **Foundry プロジェクトとモデルデプロイ：** Responses API 経由のツール呼び出し（tool calling）に対応したモデルデプロイが必要です。このデモは既存のプロジェクトを使用し、プロジェクト、エージェント、デプロイ、またはベクターストアを新規作成しません。
- **アクセス権限：**
  - モデルワークフローを実行するための、Foundry プロジェクトに対する **Foundry User** ロール。
  - ポータル上で親 Foundry リソースを閲覧する必要がある場合のみ、親リソースに対する **Reader** ロール。Reader ロールだけではこのデモは実行できません。
- **モデル利用料金の発生に関する承認。**

プロジェクトの作成、モデルデプロイ、およびロール割り当ては管理者の作業です。このラボのために過剰な権限を申請せず、プロジェクト所有者にデプロイとクォータの確認を依頼してください。

### 所要時間とコスト

- **事前準備：** パッケージのインストール時間は PC の性能やキャッシュ状況に依存します。
- **デモ本体：** セットアップ完了後、レポートの解説を含めて約 10〜15 分。モデル実行自体はデプロイ環境によって時間がかかる場合があります。
- **課金：** 1 回の実行でモデルへ複数回のリクエストを送信するため、モデル利用料金が発生します。ステップ 5 を実行する前にプロジェクト所有者の承認を得てください。
- **料金体系：** [Foundry Models pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/aoai/) および各モデルプロバイダーの料金ページを参照してください。

## ステップバイステップ・セットアップ

### 1. Azure にサインインする

**目的：** Azure サインイン認証を利用することで、API キーをローカルに保存しないようにします。

```sh
az login
```

サインイン完了後、アカウント情報を確認します。

```sh
az account show --query "{Subscription:name,Tenant:tenantId}" --output table
```

**確認ポイント：** 表示されたテナントとサブスクリプションが Foundry プロジェクトを所有していることを確認してください。トークンや認証情報をリポジトリにコピーしないでください。

### 2. プロジェクト情報を控える

[Foundry portal](https://ai.azure.com) で対象プロジェクトを開き、次の 2 点を控えます。

- **プロジェクトエンドポイント：** ポータル画面の URL ではなく、プロジェクトの完全な HTTPS アドレスです。形式は次のとおりです。
  `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`
- **モデルデプロイ名：** デプロイ名を指定します（カタログ上のモデル名と異なる場合があります）。

**確認ポイント：** そのデプロイがツール呼び出しに対応しており、デモ用の十分なクォータがあることを所有者に確認してください。

### 3. Python パッケージをインストールする

リポジトリのルートからこのケースの `source` フォルダーに移動し、Python 3.11 以降であることを確認して `.venv` を作成し、お使いの OS とシェルに対応するブロックを使用してアクティブ化します。

**Windows (PowerShell):**

```powershell
cd "industry\Retail\Foundry\Store Sales Root Cause Agent\source"
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> PowerShell の実行ポリシーにより `Activate.ps1` がブロックされる場合は、まず `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` を実行してから `.\.venv\Scripts\Activate.ps1` を実行してください。グループ ポリシーにより引き続きブロックされる場合は、Windows コマンド プロンプトを使用してステップ 3～5 を完了してください。

**Windows (Command Prompt):**

```bat
cd "industry\Retail\Foundry\Store Sales Root Cause Agent\source"
python --version
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux (bash / zsh):**

```bash
cd "industry/Retail/Foundry/Store Sales Root Cause Agent/source"
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

> Debian/Ubuntu で `venv` または `ensurepip` が見つからない場合は、先に `python3-venv` をインストールしてください。

ターミナル プロンプトに `(.venv)` が表示されることを確認してから、固定バージョンのパッケージをインストールします。

```sh
python -m pip install -r requirements.txt
```

**確認ポイント：** ターミナル プロンプトに `(.venv)` が表示され、パッケージのインストールがエラーなく完了することを確認してください。ステップ 4 と 5 は `.venv` をアクティブにしたまま `source` フォルダーに留まって実行します（新しいターミナルを開いた場合は、先に `source` フォルダーへ戻り、ステップ 3 の OS に対応するコマンドで `.venv` を再アクティブ化してください）。

### 4. プロジェクト情報を設定する

このデモは、ローカルの `.env` ファイルからプロジェクトエンドポイントとモデルデプロイ名を読み込みます。このファイルは Git の管理対象外（ignored）です。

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

`code` が利用できない場合は、任意のテキスト エディターで `.env` を開いてください。

`<...>` のプレースホルダーをステップ 2 で控えた値にすべて置き換えます。

```dotenv
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<model-deployment-name>
```

**確認ポイント：** `<...>` が残っていないこと、および `.env` に API キーが含まれていないことを確認してください。ターミナルの環境変数は `.env` より優先されるため、競合する環境変数がある場合は削除してください。

### 5. 調査を実行する

> **出力言語に関する注意：** プログラムのコンソール出力および生成される調査レポートは**英語**で出力されます。

プログラムは次の固定の問いを投げかけます。

```text
Why did Footwear net sales at Juniper Lane's Riverside store drop sharply
in 2025-W20 and stay well below target through 2025-W22, and what should
operations verify before transferring stock to Riverside or adding Riverside
to the Footwear Refresh promotion?
```

次のコマンドは**課金対象のリクエストをモデルに送信します**。

計算済みの日次根拠、選定した店舗フィードバック、2 件の過去レビュー本文は設定済みの Foundry deployment に送信されます。提供されたケースファイルのみを使用し、実在の顧客・従業員データに置き換えないでください。

`source` フォルダーにいて、ターミナル プロンプトに `(.venv)` が表示されていることを確認します（新しいターミナルを開いた場合は、ステップ 3 の OS に対応するコマンドで `.venv` を再アクティブ化してください）。

```sh
python main.py
```

レポートが完了するまで待ってください。デプロイにより 1 回あたり約 2～3 分かかる場合があります。実エラーがない限り、中断して再実行しないでください。
待機中は、対応する README の 60 秒プレゼン用ストーリーを使って、業務上の問いと 3 つのロールを説明してください。

モデルに問い合わせる前に、プログラムは全 2,424 件のレコードを検証し、次のようなバナーを表示します。

```text
Local inputs checked (2,240 style x size-group records reconciled to weekly
totals for W19-W22). Riverside large/wide stockout share:
2025-W19=0.0%, 2025-W20=67.1%, 2025-W21=32.9%, 2025-W22=70.0%.
Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...
```

大きめ・ワイド幅サイズの欠品率は、**週あたり 70 の営業開始時スロット**（5 型番 × 2 サイズグループ × 7 日）を分母にしています。たとえば W20 は 70 件中 47 件が開店時に在庫 0 です。これは台帳上の在庫状況であり、顧客の未充足需要を直接測った割合ではありません。

`Footwear Refresh` は 20% プロモーションで、W19～W24 の間、Metro North の Harbor Central と Pine Street のみが対象です。Riverside は Coastal East にあり、現在は対象外です。

モデル処理が完了すると、1 通のレポートが出力されます。表現を変えるためだけにコマンドを再実行せず、同じ根拠基準でレポートを評価してください。

### 6. レポートを読み解く

このデモは根本原因を断定しません。有用なレポートには、**Summary**（要約）、**Ranked hypotheses**（優先度付き仮説）、**Evidence gaps**（根拠の不足点）、**Next checks**（次の確認項目）、**Who decides**（意思決定者）の 5 つの英語セクションが含まれます。

| 期待される所見 | 重要である理由 | 次に確認すべき事項 |
|---|---|---|
| W20 の売上低下は主に販売数量（足数）の減少によるもの | 平均販売単価が約 `$42` で横ばいのまま、販売足数が W19 の 1,234 足から W20 の 860 足へ減少した | 大きめ・ワイド幅サイズの欠品パターンと、機会損失データおよび実地棚卸結果を照合する |
| 火・金曜のフットウェア便が一部納品または未納品となった後、大きめ・ワイド幅サイズグループにサイズ欠けが生じた | W19 は健全な在庫状態だったが、その後の納品イベントは W20 と W22 のサイズ欠けと一致する一方、一部の前後比較は同じ方向に動いていない | 型番・サイズグループ別の物流センター（DC）ピッキング明細と、売場・バックヤードの実地棚卸数を確認する |
| W21 は部分的に回復したが、売上金額の反発全体を販売足数だけでは説明できない | W20 の単価水準では、+62 足の増加で説明できるのは W20〜W21 の `$6,277` 反発の約 42% にすぎず、残りは未解明な単価・構成比（ミックス）の上昇によるもの | SKU 構成比、価格改定、値引き履歴を確認する |
| `Footwear Refresh` の対象外である点は背景情報にはなるが、急落の証明にはならない | Riverside は同プロモーションの対象外。同じ Coastal East の Hillcrest も対象外かつ大きめ・ワイド幅の欠品は 0 件だが、目標達成率は 95.0%／91.4%／84.9%／84.0% まで下がった。一方、対象内の Harbor Central は W21 に 79.8% まで落ちた。対照店舗の根拠は両方向に働く | まず在庫を正常化し、管理された検証で Riverside を対象に追加する価値を判断する |
| 来店客数や新任の部門責任者は、主因としてデータで裏付けられない | Riverside 店の不振はフットウェア部門固有であり、`DL-03` の着任は火〜木曜にすでに売上が弱含んだ後の W20 金曜である | 同様の在庫条件下で比較し、観察データとしての限界を明示しておく |
| W19〜W22 の粗利率低下は未解決のまま残っている | 粗利率は 45.8% から 38.5% へ低下したが、提供ファイルには原価、運賃、緊急配送費、ロス、SKU ミックスの詳細が含まれていない | 粗利改善策を提案する前に、原価・運賃・ロス・構成比の粗利ブリッジを作成する |

具体的な言い回しや順位付けは実行ごとに変わる場合があります。上記の表は、**確定的なローカルデータに基づく受入ガイド**であり、逐語一致する台本ではありません。上記の実行時間は以前の実測で、deployment や最終 prompt の改訂により変わる可能性があります。

### このデモが示すこと・示さないこと

- **示すこと：** 確定的なデータ検証と、根拠に基づく調査の出発点を生み出す再現性の高い 3 ロール調査フロー。
- **示さないこと：** 確定した根本原因、自動的な在庫移動、Riverside のプロモーション対象追加の承認、または人事上の判断。ここでの観察結果は統制実験ではありません。

### 完了の目安

大きめ・ワイド幅サイズの在庫不足という最有力仮説、その仮説の限界、そして次の検証ステップを自分の言葉で説明できれば完了です。最終的なオペレーション上の意思決定は地域オペレーション責任者が行います。

## テスターチェックリスト

別のチームメンバーがこのラボを再現検証する際に使用します。使用した環境と正確なモデルデプロイ名を記録してください。

**環境：** OS とシェル：____ | Python バージョン（`python --version` / `python3 --version`）：____ | モデルデプロイ名：____

| # | 確認項目 | 合否 | メモ |
|---|---|---|---|
| 1 | 「始める前に」の内容が明確で、プレゼン担当者がプロジェクト、モデルデプロイ、アクセス権限、課金承認を揃えていた。 | | |
| 2 | ステップ 1〜4 を自力で完了できた（`.venv` のアクティブ化、パッケージのインストール、プレースホルダーのない `.env` の作成を含む）。 | | |
| 3 | ステップ 5 で、モデルワークフローの実行前にローカル入力の突合バナーが表示された。 | | |
| 4 | レポートに必須の 5 セクションがすべて含まれていた。 | | |
| 5 | W19〜W22 の Riverside 店フットウェア売上が `$51,862`、`$36,161`、`$42,438`、`$35,309` と一致していた。 | | |
| 6 | レポートが、大きめ・ワイド幅のサイズ欠けパターンと納品イベントを在庫不足仮説に結び付けていた。 | | |
| 7 | W21 の 62 足増加による寄与を、Riverside の未解明な平均単価・構成比の変化から分け、他店舗との差も示している。 | | |
| 8 | レポートが原因を断定したり、`DL-03` に責任を帰したり、`Footwear Refresh` を原因の証明として扱ったりしていない。 | | |
| 9 | CSV ファイル、列名、過去レポートのセクションへの引用が提供データと整合している。 | | |
| 10 | 最有力仮説、その限界、次の確認ステップを自分の言葉で説明できる。 | | |

## トラブルシューティング

### ステップ 5 で赤い `Traceback` エラーが出た場合

まず最終行を確認してください。

| 最終行の表示 | 対処方法 |
|---|---|
| `Set FOUNDRY_PROJECT_ENDPOINT to a real value` または `Set FOUNDRY_MODEL to a real value` | ステップ 4 をやり直し、両方のプレースホルダーを実値に置き換えてください。 |
| `FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint on services.ai.azure.com.` | ポータルページやその他の host ではなく、`https://<resource-name>.services.ai.azure.com/api/projects/<project-name>` 形式のプロジェクトエンドポイントを使用してください。 |
| `Timed out waiting for Azure CLI` | プログラムは Azure CLI が token を返すまで最大 30 秒待機します。まず `az account get-access-token --resource https://ai.azure.com --query expiresOn -o tsv` を 1 回実行して、サインイン状態と待ち時間を確認してください。このコマンドが速やかに成功するまで、モデルワークフローを再実行しないでください。 |
| `Azure CLI not found on path` または Azure 認証エラーが表示される | Azure CLI をインストールして再度サインインし、正しいサブスクリプションとテナントを確認してください。 |
| `ModuleNotFoundError`（例：`No module named 'agent_framework'`） | `source` フォルダーにいることを確認し、ステップ 3 のお使いの OS に対応するコマンドで `.venv` を再アクティブ化して、プロンプトに `(.venv)` が表示されることを確認してください。 |
| データ検証メッセージで特定の CSV 名や行の不整合が示される | 提供された CSV を編集しないでください。ケースを再ダウンロードするか、他のファイルを書き換えない方法で Git から該当ファイルのみを復元してください。 |

### サインイン、権限、またはクォータのエラー

サインイン中のテナントがプロジェクトを所有していること、および所有者が **Foundry User** ロールを割り当てていることを確認してください。公開済みエージェントエンドポイント向けのロールはプロジェクトアクセス権限の代替にはなりません。スロットリングやクォータエラーが発生した場合は処理を停止し、プロジェクト所有者に相談してください（再試行のたびに課金が発生します）。

### パッケージインストールエラー

`source` フォルダーにいて、`(.venv)` がアクティブな状態で次のコマンドを実行してください。PowerShell のグループ ポリシーで `Activate.ps1` がブロックされる場合は Windows コマンド プロンプトに切り替えてステップ 3～5 を完了してください。

```sh
python -m pip install -r requirements.txt
```

パッケージは検証済みのバージョンに固定されています。組織のポリシーで依存関係ソースがブロックされている場合は、デモ用にパッケージバージョンを変更するのではなく、パッケージ管理者に相談してください。

### 記号や文字が文字化けする場合

このプログラムは UTF-8 で出力します。リダイレクトした出力が文字化けする場合は、UTF-8 として開いてください。

## クリーンアップ

このデモは Foundry リソースを作成しないため、削除すべきクラウドエージェントやベクターストアはありません。共有プロジェクトとモデルデプロイはそのまま維持してください。ローカルの `.venv` と `.env` は `source` フォルダー内に残り Git の管理対象外となっています。不要になった場合のみ、これらのローカルファイルを削除してください。

## SDK リファレンス

- [Microsoft Agent Framework documentation](https://learn.microsoft.com/agent-framework/)
- [Pinned Foundry integration](https://pypi.org/project/agent-framework-foundry/1.16.1/)
- [Pinned orchestration package](https://pypi.org/project/agent-framework-orchestrations/1.4.2/)
