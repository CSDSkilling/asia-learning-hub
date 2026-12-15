**言語：** [English (Primary)](../../prompt-pack.md) · [简体中文](../zh-CN/prompt-pack.md) · [繁體中文](../zh-TW/prompt-pack.md) · **日本語** · [한국어](../ko/prompt-pack.md)

# Excel Copilot 財務監査・段階的プロンプトパック

English ([../../prompt-pack.md](../../prompt-pack.md)) が主要な権威版です。ローカライズに疑義がある場合は English 版を参照してください。

[README](./README.md)、[ラボ](./lab.md)、[講師ガイド](./instructor-guide.md) と併せて使用します。

## 1. Stage 1 — ブックを理解する（プロンプト）

- **対象：** `General_Ledger`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
General_Ledger テーブルについて、新任の監査チームメンバー向けに、日付範囲、合計行数、Source と Entity の内訳、負の金額やテキスト形式のタイムスタンプなどのデータ上の注意点を、5 つの箇条書きで要約してください。
```

## 2. Stage 1 — ブックを理解する（フォローアップ）

- **対象：** `General_Ledger`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
このテーブルのどの列を確認すれば、通常とは異なる Manual 仕訳を特定できますか。また、このブック内のどのワークシートに参照データがありますか。Trainer_Answer_Key は開いたり参照したりしないでください。
```

## 3. Stage 2 — 基本編集：強調表示、フィルター、並べ替え（プロンプト）

- **対象：** `General_Ledger` — `Local Amount`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Local Amount のセルのうち、50,000 を超える値、または -50,000 未満の値を、薄い赤の塗りつぶしと濃い赤の文字色で強調表示してください。
```

## 4. Stage 2 — 基本編集：強調表示、フィルター、並べ替え（フォローアップ）

- **対象：** `General_Ledger`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Source = Manual のみが表示されるようにテーブルをフィルターし、Local Amount を降順（大きい順）に並べ替えてください。その後、正の値で上位 3 件の Manual 仕訳と、符号付き最小の Local Amount（最も小さい負の値）の Manual 仕訳を一覧にしてください。
```

- **状態：** Stage 3 の前にフィルターをクリアし、`Journal ID` の並べ替えを A→Z に戻します。

## 5. Stage 3 — 数式フラグと数式の説明（プロンプト）

- **対象：** `General_Ledger`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Prepared By と Approved By が一致する場合に Yes と表示する Self_Approved 列と、Posting Time が 20:00 より後の場合に Yes と表示する Late_Posting 列を追加してください。
```

## 6. Stage 3 — 数式フラグと数式の説明（フォローアップ 1）

- **対象：** `General_Ledger`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Self_Approved と Late_Posting の両方が Yes となる Manual 仕訳は何件ありますか。Journal ID、Description、Local Amount とともに一覧にしてください。
```

## 7. Stage 3 — 数式フラグと数式の説明（フォローアップ 2）

- **対象：** `General_Ledger` — `Late_Posting`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Late_Posting 列の数式をステップごとに説明し、Posting Time が 20:00 というテキストの場合（例：JRN-001658）に何が返されるか確認してください。
```

- **状態：** Stage 3 の後にフィルターをクリアします。

## 8. Stage 4 — パターンの可視化：ピボットテーブルとグラフ（プロンプト）

- **対象：** `General_Ledger`。新しいワークシートにピボットテーブルを作成
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
GeneralLedgerTable から新しいワークシート上にピボットテーブルを作成し、Posting Date を Month 単位でグループ化して行に配置し、Source を列に配置し、値として Count of Journal ID と Sum of Local Amount の両方を表示してください。
```

## 9. Stage 4 — パターンの可視化：ピボットテーブルとグラフ（フォローアップ）

- **対象：** 新しいピボットテーブル ワークシート
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Manual 仕訳の月別 Count を示すグラフを作成し、ピボットテーブルで最も際立つ月を説明してください。
```

## 10. Stage 5 — 例外を探索し、ベンダーを確認する（プロンプト）

- **対象：** `General_Ledger`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **状態：** Stage 5 の前に `General_Ledger` へ戻ります。

```text
同じ転記日に同じベンダーへ計上された同額の仕訳、SGD 25,000 をわずかに下回る金額の仕訳、12 月の丸め金額の Manual 仕訳など、異常の可能性がある仕訳を見つけ、それぞれが異常と考えられる理由を説明してください。
```

## 11. Stage 5 — 例外を探索し、ベンダーを確認する（フォローアップ）

- **対象：** `General_Ledger` と `Vendors`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Vendors ワークシートで各 Vendor ID を参照し、Dormant または Related Party に該当するベンダーに関連付けられた仕訳にフラグを付けてください。
```

## 12. Stage 6 — 上位 5 件を優先順位付けし、レビューする（プロンプト）

- **対象：** `General_Ledger` と `Audit_Findings`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
優先度順に上位 5 件の例外を要約し、Journal ID、金額、異常と考えられる理由、取得すべき証跡を示してください。
```

- **状態：** `Trainer_Answer_Key` を開く前に、上位 5 件を `Audit_Findings` に手動でコピーします。

## 13. 任意演習 A — Python in Excel を使った高度な分析（プロンプト）

- **対象：** `General_Ledger`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **状態：** 任意演習 A の前に `General_Ledger` へ戻ります。

```text
GeneralLedgerTable に対して Python in Excel を使用し、Posting Time を時間帯別および Source 別に分析してグラフを作成し、各 Currency の FX Rate の整合性を確認して外れ値にフラグを付けてください。
```

## 14. 任意演習 B — Expenses の重複（プロンプト）

- **対象：** `Expenses` — `ExpensesTable`
- **ファイル：** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
ExpensesTable で重複する請求と、Approver が Employee ID と一致する請求（自己承認フラグ）を検出してください。
```

## 15. 任意演習 C — 法人税レビュー：Tax_Adjustments（プロンプト）

- **対象：** `Tax_Adjustments`
- **ファイル：** [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)
- **状態：** 任意演習 C になってから `05_Corporate_Tax_Computation.xlsx` を開きます。

```text
監査シニアとして回答してください。Tax_Adjustments ワークシートで、Evidence Status が Provided ではない項目を一覧にし、まだ必要な証跡と、各項目が記載されている行を示してください。これらは研修用の前提であり、税務助言ではないと明記してください。
```

## 16. 任意演習 C — 法人税レビュー：Review_Summary（プロンプト）

- **対象：** `Review_Summary`
- **ファイル：** [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)

```text
監査シニアとして回答してください。Review_Summary で各領域について結論と次のアクションの案を作成し、まだ必要な証跡を特定してください。税務上の意見は示さず、これらは研修用の前提であることを明記してください。
```

- **状態：** `Tax_Computation` は手動トレース用で、Copilot プロンプトはありません。

Copilot が提案し、チームが検証します。研修演習専用であり、監査または税務の助言ではありません。
