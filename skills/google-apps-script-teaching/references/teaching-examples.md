# 教學案例與共同規格

## 設計原則

教學模式使用同一個「活動報名與通知系統」逐步擴充，不讓初學者在每一課重新理解不同情境。三個案例合起來涵蓋 Google Sheets、Google Forms、Google Docs、Google Drive、Gmail、觸發器、Web App、Webhook、資料驗證與批次處理。

所有程式、終端機命令及本機檔案由 AI Agent 處理。使用者不需要親自寫程式，只需學會活動報名與通知系統實作流程中當下必要的 UI 操作，親自執行遠端測試、查看 Log、檢查 Google 服務中的實際成果，並處理必要的 Google 登入、OAuth、Script Properties 輸入及遠端操作確認。沒有實際用到的介面不強迫教學。

教學說明一律以完全不懂程式語言的普通人為對象。Agent 使用短句、白話與一步一動作的方式引導，不要求使用者理解語法，也不一次解釋過多專有名詞。

## 案例一：報名資料收集

### 可見成果

使用者填寫練習用 Google Form 後，回覆會進入 Google Sheets；處理函式會驗證姓名、Email 與活動場次，並在工作表寫入處理狀態。

### 使用服務

- Google Forms
- Google Sheets
- 表單提交觸發器

### 練習概念

- 表單回覆與試算表資料列的關係。
- 必填欄位、Email 格式及允許值驗證。
- 正常資料、錯誤資料及空白資料測試。
- 每次處理只更新必要欄位。
- 從編輯器下方的「執行記錄」閱讀中文 Log。

## 案例二：文件與通知產生

### 可見成果

Agent 從尚未處理的報名資料批次建立 Google Docs，存入指定 Google Drive 資料夾，再把確認文件以 PDF 附件寄到使用者自己的測試信箱；重複執行不會重複建立文件或寄信。

### 使用服務

- Google Sheets
- Google Docs
- Google Drive
- Gmail
- 時間型觸發器

### 練習概念

- `getValues()`、陣列處理及 `setValues()` 批次寫回。
- 從 Script Properties 讀取範本、資料夾及測試信箱設定。
- 使用處理狀態或唯一識別碼避免重複結果。
- 只寄到 `TEST_EMAIL`，不得使用表單填寫者的 Email。
- 寄送前清楚確認，寄送後記錄狀態；不確定上次是否成功時停止，不自動重寄。
- 手動測試通過後才考慮建立觸發器。

## 案例三：外部資料入口

### 可見成果

簡單 Web App 可顯示測試狀態；`doPost(e)` 可接收不含敏感資料的測試 Webhook，驗證內容後寫入練習用 Google Sheets。

### 使用服務

- Web App
- Webhook
- Google Sheets
- `ContentService` 或 `HtmlService`

### 練習概念

- `doGet(e)` 與 `doPost(e)`。
- JSON 解析、必要欄位驗證及中文錯誤回應。
- 執行身分、存取權限及測試網址。
- Webhook 重送時不重複建立資料。
- 先做無遠端副作用的本機測試，再由 Apps Script 對實際 `/exec` 網址送出測試 POST。
- 部署前確認、使用實際網址驗證，完成後封存公開測試 deployment。

第一版 Webhook 只使用假資料，不接收密碼、付款資料、OAuth Token 或真實敏感個資。API Key、第三方 Token 與正式 Webhook 驗證只教導安全存放及設定檢查，不在第一版串接外部付費服務。

## Script Properties 共同規格

### 建議屬性名稱

依案例實際需求選用，不為未使用的服務建立多餘設定：

- `SPREADSHEET_ID`
- `FORM_ID`
- `DOC_TEMPLATE_ID`
- `OUTPUT_FOLDER_ID`
- `TEST_EMAIL`
- `API_KEY`
- `THIRD_PARTY_TOKEN`

### 操作規則

1. Agent 先列出本課需要的屬性名稱、用途及是否敏感。
2. 第一次設定 Form ID、Spreadsheet ID、Document ID、Folder ID 或其他 Google 資源 ID 前，Agent 先說明 ID 是資源的「門牌號碼」：程式靠它持續操作同一份資源；使用指令碼屬性可讓設定與程式碼分開，換資源時不用改程式，也不把私人 ID 寫進原始碼、Log 或 Git。
3. Agent 建立讀取設定及檢查缺漏的程式，但不得把實際值寫入原始碼。
4. 一般 Google 資源 URL／ID 等非敏感設定，可由使用者主動貼給 Agent；Agent 擷取後說明 ID 位於 URL 的哪一段，並提供可複製的值。
5. 使用者到 Apps Script「專案設定」的「指令碼屬性」，依序使用「編輯指令碼屬性」、「新增指令碼屬性」及「儲存指令碼屬性」親自輸入實際值。
6. Agent 不要求使用者把 API Key、Token、密碼、Client Secret、Webhook Secret、Private Key 或 OAuth 憑證貼進對話；這些值由使用者自行輸入。
7. `clasp`、Git 與範例檔案只保存屬性名稱或 placeholder，不保存實際值。
8. 程式只記錄「已設定／未設定」，不得把實際值輸出到 Log。
9. Google 帳號密碼、OAuth access token 及 refresh token 永遠不得存放。

`SPREADSHEET_ID`、`FORM_ID`、`DOC_TEMPLATE_ID` 與 `OUTPUT_FOLDER_ID` 是專案設定，不等同密碼；仍採最小揭露原則，不在公開範例中使用真實值。

Script Properties 是避免把設定硬寫進程式與 Git 的基本做法，但不是專業秘密管理系統。擁有專案編輯權限的人可能透過專案或程式接觸到共用設定，因此不得把不應與專案編輯者共享的機密放入其中。

## 中文 Log 共同規格

### 狀態格式

主要函式至少輸出開始、成功及失敗紀錄；需要時加入設定、進度、略過及警告：

```javascript
console.info('[開始] 準備處理報名資料｜測試模式=true');
console.info('[設定] 必要的指令碼屬性均已設定');
console.info('[進度] 正在處理第 3 筆資料');
console.warn('[略過] 第 3 筆資料已經處理完成');
console.info('[成功] 已建立文件並寄出 Gmail 測試郵件');
console.error('[失敗] 無法建立文件｜原因：找不到指定資料夾');
```

### 撰寫規則

- Log 使用繁體中文，清楚說明目前步驟及結果。
- 可記錄函式名稱、測試模式、資料列、處理數量及非敏感識別資訊。
- 不記錄 API Key、Token、密碼、OAuth 憑證、完整郵件內容或不必要的個資。
- 發生錯誤時寫出失敗步驟及可採取的下一個檢查動作。
- 不只輸出原始物件或英文例外；Agent 必須補上初學者可理解的中文脈絡。
- 使用者主要從 Apps Script 編輯器下方的「執行記錄」查看本次結果；需要追查先前執行時，再使用左側「執行項目」。

## 每課測試規格

每一課至少完成下列測試：

1. **設定檢查**：必要 Script Properties 齊全時可執行；缺少時顯示中文錯誤，且不繼續寫入資料。
2. **正常案例**：一筆有效測試資料產生預期結果。
3. **錯誤案例**：空白或格式錯誤資料被拒絕，且 Log 說明原因。
4. **重複執行**：同一筆資料重跑不會產生重複文件、郵件或資料列。
5. **批次案例**：需要批次處理的課程同時測試零筆、一筆及多筆資料。
6. **可見結果**：使用者能在 Sheets、Docs、Drive、Gmail 收件匣／寄件備份或 Web App 回應看到結果。
7. **可診斷結果**：編輯器下方的執行記錄包含相符的中文 Log。

測試只使用專用練習檔、測試資料夾、假資料及使用者自己的測試信箱。若要刪除測試資料、建立觸發器、執行 `clasp push` 或部署，必須先取得使用者確認。

## Agent-first 修改循環

每次增加功能時固定依序執行：

1. Agent 用一句話說明本次完成後看得到的結果。
2. Agent 在本機撰寫或修改程式及測試。
3. Agent 執行語法、型別、格式及可在本機完成的測試。
4. 通過驗證後，Agent 檢查敏感資料並主動建立只包含本次變更的本機 Git commit；使用者明確停用 Git 時除外。
5. Agent 說明 Git commit、待上傳檔案、目標 Script 專案及可能新增的 OAuth 權限。
6. 取得使用者確認後，Agent 才執行 `clasp push`。
7. Agent 指出本課要使用的 Apps Script UI 位置、測試函式及成功判斷方式。
8. 使用者親自在 Apps Script UI 執行測試、查看編輯器下方的執行記錄，並檢查 Google 服務中的可見成果。
9. 使用者回報自己的判讀；Agent 根據實際結果判斷完成或留在同一課修正。

使用者不需要複製貼上或修改程式。Agent 只提供目前驗證步驟所需的介面操作，不把程式撰寫工作轉交給使用者，也不代替使用者完成教學中的最終驗證。

Agent 預設不操作使用者的電腦或瀏覽器 UI，除非使用者明確要求。程式依功能拆分但控制檔案數量；引導測試時，先說明檔案、函式、用途及預期結果。
