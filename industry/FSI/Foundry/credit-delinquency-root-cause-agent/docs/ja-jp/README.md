# Credit Delinquency Root-Cause Agent

[English](../../README.md) | [繁體中文（台灣）](../zh-tw/README.md) | [简体中文](../zh-cn/README.md) | [日本語](../ja-jp/README.md) | [한국어](../ko-kr/README.md)

**延滞急増から調査計画へ：** 1 つの Microsoft Foundry モデル上で 3 つの AI ロールが動作し、Credit Risk Manager が与信審査ルールを変更する前に何を確認すべきか判断できるよう支援する、短い Python デモです。

**対象者：** 金融サービスのお客様に Microsoft Foundry を紹介する MTT。**形式：** 1 つのコマンド、1 つのレポート、フロントエンドなし。

> **デモ専用です。** このケースに含まれる会社、融資、人物、商品、管理策、インシデントはすべて架空のものです。レポートを信用判断、与信審査上の推奨、詐欺判定、または本番ポリシーに使用しないでください。

## ビジネス シナリオ

Contoso Bank は架空のリテール貸し手です。同社の Digital Unsecured Personal Loan ポートフォリオでは、通常、各月のオリジネーション ビンテージで 1,000 件の合成融資を計上します。この学習コホートでは、早期延滞とは、オリジネーション後 90 暦日以内のいずれかの時点で 30 日以上の支払い遅延が発生した融資（`ever_30dpd_within_90d`）を指します。

以下の 4 つのビンテージは、いずれも `2026-08-05` の締め日時点で 90 日間の観察期間を完了していました。

| オリジネーション ビンテージ | 2026-01 | 2026-02 | 2026-03 | 2026-04 |
|---|---:|---:|---:|---:|
| 早期延滞 | 2.00% | 2.50% | **4.80%** | 2.10% |
| 延滞件数／計上件数 | 20 / 1,000 | 25 / 1,000 | **48 / 1,000** | 21 / 1,000 |

Credit Risk Manager は、**何が**変化したかは把握していますが、その**理由**は把握していません。新しい `CAMP-SPRING` 獲得キャンペーンは `2026-03-02` に開始されて 4 月まで継続し、`TEAM-D` は 3 月に参加し、所得確認 fallback はその両方の前から増加していました。このデモで扱う質問は次のとおりです。

> Why did 90-day early delinquency (30+ DPD within 90 days) spike in the 2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal Loan portfolio, and what should we verify before changing underwriting rules?

| 証拠の手掛かり | このデモの正確な観察値 |
|---|---|
| fallback のドリフトが先に開始 | `stated_fallback` は `2026-02 H2` に **16.0%** へ達し、`CAMP-SPRING` の初出日 `2026-03-02` と `TEAM-D` の初出日 `2026-03-11` より前でした。 |
| 3 月に構成が変化 | `stated_fallback` は `2026-03` に **38.0%** へ達し、1 月から 3 月の率・構成分解では `+2.80 pp` 増加のうち **+2.42 pp** が fallback の構成に起因します。 |
| 競合する説明は同時に変化せず | `CAMP-SPRING` は 4 月も継続しましたが、fallback コホートは 3 月の 160 件から 4 月の 30 件へ減少し、`TEAM-D` も 3 月 `2/120`、4 月 `3/160` のまま継続しました。ポートフォリオ早期延滞は 2.10% に回復しました。 |

| | |
|---|---|
| **目的** | 考えられる説明を順位付けし、証拠に基づく確認事項を選びます。 |
| **実行内容** | 1 つの Python コマンド。 |
| **得られるもの** | 主要仮説、競合する説明、証拠ギャップ、次の確認事項を含む 1 つのレポート。 |

## 課題とメリット

| 課題 | このデモで示す内容 |
|---|---|
| 月次合計からは急増は分かりますが、メカニズムは分かりません。 | 融資レベルのツールが、所得確認経路、キャンペーン、スコア帯の構成、審査ルーティングを比較します。 |
| 複数の条件がほぼ同時に変化しました。 | 率と構成の分解により、構成変化とグループ内の率変化を分離します。 |
| 過去の類似インシデントによってチームに偏りが生じる可能性があります。 | 2 件の過去レビューが確認事項を導きますが、過去の根本原因を現在の証拠として扱いません。 |
| 説得力のある主張によって、観察結果が意思決定に変わる可能性があります。 | 最終レポートでは、ポリシーを変更したりチームを責めたりせず、仮説、証拠の限界、人間の責任範囲を明示します。 |

## デモの仕組み

コマンドを 1 つ実行します。続いて、3 つのロールが順番に作業し、それぞれの結果を次のロールへ渡します。

| 出力に表示されるロール | 役割 |
|---|---|
| **Data analyst** (`DataAnalysisAgent`) | 4,000 行すべての融資データを検証および集計し、ビンテージ、確認方法、キャンペーン、審査チームに関する正確な証拠を計算します。 |
| **Past-case reviewer** (`KnowledgeAgent`) | 関連する所得確認レビュー 1 件と、対照となるコブランド カードの詐欺レビュー 1 件を読み、各レビューが適用されるか否かとその理由を説明します。 |
| **Report writer** (`ReportAgent`) | 証拠をまとめ、説明を順位付けし、証拠ギャップを挙げ、確認事項を提案します。 |

Python ツールが数値を計算して検証するため、モデルが生の行から数値を推測することはありません。Microsoft Agent Framework は、コンパクトな JSON 証拠パッケージを `DataAnalysisAgent` から `KnowledgeAgent`、`ReportAgent` へ順に渡します。ツール出力と 2 件の過去レビューは Foundry モデルへ送信されるため、ローカル コンピューターだけに保持されません。3 つのロールはすべて、既存の同じ Microsoft Foundry モデル デプロイを使用します。

このデモでは、Foundry に agent、プロジェクト、デプロイ、API、データベース、フロントエンドを作成しません。

## 重要な要点とトークポイント

- **検出から調査へ：** ダッシュボードや Copilot レビューで延滞の変動を確認できます。このデモでは、なぜ変化したか、チームが次に何を確認すべきかを調べます。
- **ツールが計算し、agent が説明：** 正確な件数と率は Python から得られます。モデルが証拠を読みやすい調査内容に変換します。
- **判定ではなく仮説：** レポートは説明を順位付けし、まだ不足している情報を記録します。これらは仮説であり、最終判断は Credit Risk Manager が行います。
- **現実的な規模と小さなコンテキスト：** CSV には 4,000 件の合成融資がありますが、モデルが受け取るのは数千行の生データではなく、コンパクトな集計証拠です。

## デモを開始する

> **次へ：** [SETUP.md](SETUP.md) を開き、最初から最後まで実行してください。サインインし、既存の Foundry プロジェクトを構成して、調査を実行し、レポートを解釈します。

Python 3.11 以降、Azure CLI、および Responses API を介したツール呼び出しをサポートするモデル デプロイを含む Foundry プロジェクトが必要です（Windows PowerShell/CMD または macOS/Linux bash/zsh）。**モデル リクエストには料金が発生します。**

## データと関連資料

すべてのレコードは架空のものです。このデモはグローバルな学習シナリオを使用しており、実在する Contoso Bank や規制上のしきい値を説明するものではありません。

| ファイル | 内容 |
|---|---|
| [loan_originations.csv](../../data/loan_originations.csv) | 4 つの月次ビンテージにわたる 4,000 件の合成計上済み融資 |
| [portfolio_monthly_summary.csv](../../data/portfolio_monthly_summary.csv) | 対象ポートフォリオと 3 つの背景比較用商品のみを含む 16 行の月次データ |
| [risk_monitoring_metrics.csv](../../data/risk_monitoring_metrics.csv) | ターゲット、ベンダー ラベル、リスク評価を含む 16 行の月次リスク データ |
| [Income-verification review](../../knowledge/review_2025_income_verification_fallback.md) | 検証タイムアウトと fail-open 経路に関する、関連性のある 2025 年の過去ケース |
| [Co-brand card fraud review](../../knowledge/review_2024_cobrand_card_synthetic_id_ring.md) | 合成 ID による詐欺リングに関する、対照的な 2024 年のケース |

**データ ディクショナリ：** [DATA_DICTIONARY.md](../../DATA_DICTIONARY.md) は英語版のみです。すべてのフィールド、固定された件数表、公開されている規模の参考、検証チェック、証拠の境界を定義しています。

## 付録：Microsoft Learn との対応

**コース：** [AI-3026-A: Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/courses/ai-3026)

| Learn モジュール | このデモへの適用 |
|---|---|
| [Develop an AI agent with Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/develop-ai-agent-with-semantic-kernel/) | Foundry に接続し、ローカルの検証関数とドキュメント読み取り関数を agent ツールとして公開 |
| [Orchestrate a multi-agent solution using Microsoft Agent Framework](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/) | [シーケンシャル オーケストレーション](https://learn.microsoft.com/en-us/training/modules/orchestrate-semantic-kernel-multi-agent-solution/5-use-sequential-orchestration)を適用し、分析、過去ケースのレビュー、レポート作成の順に実行 |

これは各目標の業界向け拡張であり、公式ラボの代替ではありません。agent は、既存のモデル デプロイに対してローカルで実行されます。
