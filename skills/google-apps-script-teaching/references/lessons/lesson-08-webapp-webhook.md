# 第 8 課：Web App／Webhook

## 本課成果

以實際測試網址取得系統狀態，並用 `doPost(e)` 接收不含敏感資料的假 Webhook；正常請求寫入同一份練習試算表，錯誤請求收到中文回應，相同請求重送不會重複。

## 核心概念

1. `doGet(e)` 處理瀏覽器或 HTTP GET；`doPost(e)` 處理 HTTP POST。
2. HTTP 輸入永遠視為不可信，必須先解析、驗證再寫入。
3. Webhook 可能重送；`requestId`、`LockService` 與既有資料共同防止重複。

## Agent 實作

- `doGet(e)` 只顯示簡單測試狀態，不輸出設定值、帳號或內部錯誤。
- `doPost(e)`：
  1. 限制內容類型與可接受大小。
  2. 安全解析 JSON。
  3. 驗證 `WEBHOOK_TOKEN`，比較結果不得寫入 Log。
  4. 驗證 `requestId`、姓名、Email、場次與資料來源。
  5. 使用 `LockService` 防止同時寫入。
  6. 依 `requestId` 去重後才寫入 Sheets。
  7. 回傳繁體中文 JSON 與適當成功／錯誤狀態資訊。
- 對外錯誤回應不得包含 stack trace、Script ID、屬性值或內部檔案名稱。
- 建立以下測試入口：
  - `checkLesson08Settings()`
  - `testLesson08Normal()`
  - `testLesson08InvalidJson()`
  - `testLesson08InvalidToken()`
  - `testLesson08Repeat()`

## Script Properties

| 名稱 | 用途 | 敏感性 |
|---|---|---|
| `SPREADSHEET_ID` | 寫入通過驗證的測試資料 | 不公開 |
| `WEBHOOK_TOKEN` | 驗證測試 Webhook 來源 | 敏感 |

`WEBHOOK_TOKEN` 不得出現在程式碼、測試常數、Log、Git、網址查詢參數或對話中。使用者若要用外部 HTTP 工具測試，應在自己的工具祕密欄位輸入，不能把值傳給 Agent。

使用者用自己的密碼管理器或可信任的本機產生器建立一組專用隨機測試值，直接輸入 Apps Script「專案設定 → 指令碼屬性」。Agent 不查看、不代收，也不要求使用者回傳。這組值不得重用 Google 密碼或其他服務的正式 Token。

本課藉此複習 API Key 與第三方 Token：它們也應採相同的設定與不輸出原則，但第一版不實際串接外部付費 API。

## 權限與部署說明

本課新增 Web App 部署。部署前 Agent 必須依目前 Google 介面說明並確認：

- 執行身分。
- 哪些人可以存取。
- 網址是否只用於測試。
- 公開入口會以建立者權限處理哪些資料。
- 第一版禁止付款資料、密碼、OAuth Token 或其他敏感個資。

開發測試網址與正式部署網址用途不同；必須用實際部署網址驗證，不以部署畫面顯示成功作為完成證據。

## 三個確認點

1. `clasp push`：更新 Web App 程式。
2. 建立或更新 deployment：顯示執行身分、存取者與資料範圍。
3. 實際對外 POST：顯示將送出的欄位，確認只是假資料且不包含 Token 以外的秘密。

每個確認只適用於當次摘要。未獲確認不得部署、更新部署或送出實際 Webhook。

## 遠端測試順序

1. 使用者在專案設定新增 `WEBHOOK_TOKEN`，不把值貼進對話。
2. 執行 `checkLesson08Settings()`。
3. 在編輯器執行 `testLesson08Normal()`。
4. 執行 `testLesson08InvalidJson()`。
5. 執行 `testLesson08InvalidToken()`。
6. 執行 `testLesson08Repeat()`。
7. 取得使用者確認後建立測試 deployment。
8. 用實際網址測試 `doGet`。
9. 由使用者在自己的測試工具或教學測試頁輸入 `WEBHOOK_TOKEN`，送出一筆假 POST。
10. 用相同 `requestId` 重送一次。
11. 核對 HTTP 回應、試算表與左側「執行項目」。

## 預期 Log 與回應

```text
[開始] 收到 Webhook 測試請求
[設定] SPREADSHEET_ID=已設定｜WEBHOOK_TOKEN=已設定
[成功] Webhook 測試資料已寫入｜新增=1
[失敗] Webhook JSON 格式不正確｜未寫入資料
[失敗] Webhook 驗證失敗｜未寫入資料
[略過] requestId 已處理｜沒有重複新增
```

對外回應使用簡短中文，例如：

```json
{"ok":true,"message":"已收到測試報名資料"}
```

不得回傳原始例外或屬性值。

## 驗收

- 正常：實際網址的 GET 與一筆有效 POST 都成功。
- 錯誤：無效 JSON 與錯誤 Token 都沒有寫入資料，並收到不洩漏內部資訊的中文回應。
- 重複：相同 `requestId` 重送不新增第二筆。
- 設定：Token 只顯示已設定，未出現在任何 Log、Git 或回應。
- 可見：試算表只新增一筆 Webhook 假資料。
- 部署：deployment 清單與實際網址都已查驗。

## 使用者檢查點

請使用者說明：「為什麼 Webhook 即使第一次通常只送一次，程式仍要處理重送？」並指出哪三個地方都不能出現 `WEBHOOK_TOKEN` 實際值。

完成後，Agent 回顧八課成果、列出目前仍啟用的觸發器與 deployment，詢問使用者是否要保留或另行清理；未獲確認不得刪除。
