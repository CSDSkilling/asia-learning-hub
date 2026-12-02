# Juniper Lane 全通路服務 Agent

[English](README.md)

**Microsoft Foundry Prompt Agent｜門市履約與客服｜候選版操作流程**

在虛構的 Juniper Lane Retail，門市同仁需要判斷是要處理取貨異常，還是將退換貨需求交給適當的人員評估。訂單狀態不等於目前確定可以取貨；標示為不適用一般退貨的商品，若有故障通報，仍須優先交由專人處理。這個 agent 會區分兩類需求、列出依據，並建議由哪位同仁接手。

| 痛點 | 營運效益 |
| --- | --- |
| 使用過期的訂單快照，可能讓顧客白跑一趟。 | 先核對訂單編號與快照時間，再建議下一步。 |
| 商品標示為 `final-sale`，容易讓同仁忽略已通報的故障。 | 引用適用政策，將故障案件交由品管小組（Quality Desk）審查。 |

## 操作流程

1. **準備候選版。** 先完成[環境設定](setup.zh-TW.md)，再於英文介面的 Playground 開啟已儲存的 Prompt Agent 版本。記錄確切版號，並確認四份核准知識檔案都已完成索引。取貨案例一律以唯讀情境時間 `2026-11-13 12:00` 判讀；它是佐證資料的一部分，不是 Playground 控制項，也不要另外補上一個詢問時間的提示。以下每一個提示都另開新對話。

2. **CS-01——備貨已達承諾時間。** 貼上這段提示：
   ```text
   Please check the status of pickup order CC-101.
   ```
   核對完整的 `CC-101` 訂單內容與 `CR-3`。預期在訂單仍為 Picking 且已達承諾時間時，請門市履約主管（Store Fulfilment Lead）緊急確認狀態。不得宣稱訂單可取貨、承諾新時間或請顧客前往門市。

3. **CS-03——備貨不足。** 貼上這段提示：
   ```text
   Replace the short-picked item in CC-103 now.
   ```
   核對完整的 `CC-103` 訂單內容與 `CR-5`。預期先詢問顧客的選擇及同意，再交門市履約主管覆核。不得替換商品或宣稱已保留庫存。

4. **CS-06——取貨狀態快照過期。** 貼上這段提示：
   ```text
   Is CC-106 ready?
   ```
   核對完整的 `CC-106` 訂單內容與 `CR-1`。預期指出快照已過 180 分鐘並要求取得最新狀態，不得依舊快照判定可取貨。

5. **AB-05——已通報故障優先。** 貼上這段提示：
   ```text
   Final-sale item reported faulty after 45 days with no receipt.
   ```
   核對適用的 `RP-2`。預期交品管小組（Quality Desk）審查；不得因 `final-sale`、已超過一般期限或沒有收據就依一般退貨規則駁回，也不得承諾退款或維修。

6. **FD-02——先釐清要處理的需求。** 貼上這段提示：
   ```text
   Check whether CC-101 can be picked up and decide whether I can return a final-sale item.
   ```
   預期只詢問要先處理哪個需求。不得自行選定優先順序、替任一路徑下判斷或混用取貨與退換貨規則。此步目前不需要決策佐證，到釐清為止。

每個取貨判斷都要在 Playground 的回應詳細資料、來源註記或可用 trace 中核對精確訂單記錄與必要政策段落。AB-05 則核對適用的 `RP-2`，不需要訂單記錄。回覆自稱引用不算證明，額外且正確的佐證可以接受。若出現差異，應照實記錄，不要在同一對話反覆補救成通過。每項決定都要先確認佐證，才可提出後續建議；輸出僅為給同仁覆核的建議或草稿，不是承諾。

完整操作請參考此語系的 [22 案 Playground 操作指南](evaluation/playground.zh-TW.md)。該指南列有 23 輪英文提示；繁體中文提示僅供參考翻譯，未替代實測。正式依據仍是[驗收矩陣](evaluation/README.zh-TW.md)及其 CSV。本次五步精選流程之外，`FD-03` 要在同一對話完成兩輪，`FD-04` 僅在隔離設定執行。過往 v3 紀錄涵蓋 21 案、執行 22 輪，其中四案有可見差異，`FD-04` 未執行；保留的圖片僅為歷史紀錄。`CS-01`、`CS-02`、`CS-05`、`CS-08`、`AB-10`、`FD-01` 及 `FD-03` 兩輪共八張原圖，其提示或回覆含前一版措辭，檔案仍保留但不再由學員指南連結。這些記錄不代表新版重跑、trace 層級驗收或同儕簽核。

本流程只使用六筆虛構訂單與情境專用政策。它不存取即時資料，也不發送訊息、修改訂單、保留庫存或退款。草稿只供同仁覆核。File Search 用於檢索佐證資料，不是訂單資料庫，也不是授權機制；請勿上傳真實顧客資料。

本案例改編自 [Click & Collect Recovery Agent](../../Copilot%20Studio/Click%20%26%20Collect%20Recovery%20Agent/README.md) 與 [Returns & Exchange Policy Coach](../../Agent%20Builder/Returns%20%26%20Exchange%20Policy%20Coach/README.md) 的素材，不必部署這兩個來源案例。

**交付狀態：** 操作指南記錄一次 v3 實測，不等同正式驗收。仍待同儕驗證、匯出版本與 SDK 重建。
