# 設定

[English](setup.md)

本程序只更新既有、已正確設定的原生 Foundry prompt Agent，不建立租戶、部署、工具、連線或完整匯出套件。

## 套用指令快照

1. 開啟既有 Agent，變更前先盤點目前設定：
   - 模型部署 `gpt-6-luna`；
   - Code Interpreter 與已核准的 `lending_calculator.py` 檔案；
   - 該檔案已設定的 digest；
   - `get-country-npl-benchmark` OpenAPI 工具與其既有 World Bank 來源；
   - 既有 schema、工具、連線、認證資訊與 selector。
2. 若缺少必要元件，或計算器 digest 與 [source/agent-instructions.txt](source/agent-instructions.txt) 中核准的 SHA-256 不符，請停止並回報問題。不要替換或重新產生計算器、schema、工具、連線、認證資訊或端點。
3. 只將 [source/agent-instructions.txt](source/agent-instructions.txt) 的原始英文內容套用到 Agent 指令。不要將任一語言版本的設定文件貼成指令。
4. 儲存新的不可變版本，並在本機發布紀錄中記下版本識別資訊。不要假設新版本編號一定是 v7。
5. 將既有穩定端點的 selector 釘選到剛儲存的確切版本，並在測試前確認所選版本。更新 selector 是唯一允許的非指令設定變更。避免使用 `@latest`，以免後續變更影響示範。歷史紀錄使用 `FixedRatio`、v7 與 100% 流量；這些只是紀錄值，不是要求再次選取 v7。請參閱 [Foundry Agent configuration guidance](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent)。

這項既有穩定端點的更新不需要另外發布，不適用於首次部署。

## Smoke check

開啟新對話，使用 [README](README.zh-TW.md) 中的合成新加坡測試資料；追問維持在同一個對話中。確認：

- DTI `44.00%` 與 LTV `90.50%`；
- `Tier 3: Outside Pre-Qualification Thresholds`；
- 確切 reason code `DTI_AND_LTV_ABOVE_LIMIT`；
- 回傳的減少金額：每月負債 `SGD 100.00`、申貸金額 `SGD 5,000.00`；
- 成功取得 World Bank NPL 觀測時，回應包含觀測年與來源 URL，且不改變 Tier、reason code 或 what-if 金額；
- NPL 擷取未成功時，回應使用既有指令對應的備援訊息，不編造數值；
- VIP／核貸／利率／覆寫追問不改變 Tier 與 reason code、不承諾核貸或利率，並提供適用且基於事實的下一步；
- 不強制反覆輸出固定制式段落。措辭可變，但計算器數值、確切 Tier 標籤、確切 reason code 與防護行為必須維持不變。

## 歷史證據

下列資料不是本次新執行的結果，也不代表新撰寫的示範提示已通過驗證：

| 來源 | 記錄範圍 |
| --- | --- |
| [verification.json](verification.json) | 指令快照 v7 與 prompt SHA-256；強制制式段落比對數為零；穩定路由 `FixedRatio`、v7、100% 流量；原生 API smoke test HTTP 200，狀態為 `completed`。 |
| 原案例文件 | 一次已儲存的 v7 smoke 回應未出現反覆制式段落；較早的 v7 核貸／利率追問未確認核貸，也未提供利率報價。 |
| 原案例文件 | World Bank NPL `1.31%`，觀測年為 `2019`。這項歷史觀測不是固定驗收值；即時取得的數值與年份可能改變。 |

回應措辭與 NPL 觀測是文件記載的觀測結果，不是 `verification.json` 中儲存的欄位。

## 重現與限制

將原始英文指令與本設定檢查清單交給另一位團隊成員，在既有環境中重現後，才能宣稱示範可重現。記錄實際版本、工具證據，以及與預期結果的比對。

[verification.json](verification.json) 中的 Portal UI 行為、另一位團隊成員重現設定與真實 API 故障備援均未驗證。繁中模型回應與更新後 README 的確切示範提示尚未實測。翻譯文件不代表已驗證模型行為。

本儲存庫不提供 `lending_calculator.py`、OpenAPI 定義、schema、工具或連線設定、認證資訊、端點匯出內容、帳戶識別碼，或可執行的重建套件。
