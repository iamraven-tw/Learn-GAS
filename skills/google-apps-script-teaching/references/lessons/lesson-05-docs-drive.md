# 第 5 課：Google Docs／Drive 產生文件

## 本課成果

根據一筆有效報名資料，從測試範本建立一份確認文件並放入專用 Drive 測試資料夾；文件 ID 寫回工作表，重跑不會建立第二份。

## 核心概念

1. 範本 ID 與輸出資料夾 ID 是環境設定，不是程式碼。
2. 範本裡的 `{{姓名}}` 等文字是等待程式替換的記號。
3. 把新文件 ID 記錄回試算表，程式才知道這筆資料已經處理，不會重複產生。

本課主要檔案是 `05_Documents.gs`；共用 Log 沿用 `00_Log.gs`。使用者不需要理解文件處理程式的語法。

## Agent 實作

- 將本課功能與測試輔助函式集中在 `05_Documents.gs`，不為每個小功能增加檔案。
- 建立 `createRegistrationDocument_()`。
- 從 `DOC_TEMPLATE_ID` 複製範本到 `OUTPUT_FOLDER_ID`。
- 只替換教學用記號，例如 `{{姓名}}`、`{{活動場次}}`、`{{報名編號}}`。
- 使用可辨識但不含完整 Email 的檔名。
- 建立文件成功後才把文件 ID 與狀態批次寫回。
- 若寫回失敗，Log 必須指出已建立的測試文件需要人工檢查，不可假裝整體成功。
- 建立學生真正使用的主要入口 `createPendingRegistrationDocuments()`。
- 建立以下測試入口：
  - `checkLesson05Settings()`
  - `testLesson05Normal()`
  - `testLesson05MissingFolder()`
  - `testLesson05Repeat()`
- 錯誤測試使用注入的不存在設定或測試替身，不修改真實屬性。

## 使用者操作

使用者在自己的 Google Drive 建立：

1. 一份只含假資料記號的 Google Docs 範本。Agent 提供以下可直接貼上的範本文字：

   ```text
   活動報名確認
   姓名：{{姓名}}
   活動場次：{{活動場次}}
   報名編號：{{報名編號}}
   ```

2. 一個專用的教學輸出資料夾。
3. 將一般 Google Docs 範本 URL 與 Drive 資料夾 URL 貼給 Agent。
4. Agent 擷取 ID，並用短句說明 ID 在 URL 的位置：
   - Docs：`/document/d/「文件 ID」/edit`
   - Drive 資料夾：`/folders/「資料夾 ID」`
5. Agent 提供可複製的完整 ID；使用者親自開啟 Apps Script「專案設定」，找到「指令碼屬性」，依序點擊「編輯指令碼屬性」及「新增指令碼屬性」填入資料，最後點擊「儲存指令碼屬性」。

一般 Google 資源 URL／ID 不是密碼，可由使用者主動提供給 Agent 協助擷取，但不得寫入程式、Log 或 Git。若網址含 Token、簽章或其他驗證資料，則視為敏感值，不可貼進對話。

Agent 預設只用文字引導，不代為建立範本、資料夾或操作指令碼屬性；只有使用者明確要求時才可協助 UI。工程測試由 Agent 負責，使用者親自判讀產出文件。

## Script Properties

| 名稱 | 用途 | 敏感性 |
|---|---|---|
| `SPREADSHEET_ID` | 讀取報名與寫回文件 ID | 非密碼，沿用第 2 課設定 |
| `DOC_TEMPLATE_ID` | 指定測試文件範本 | 非密碼，仍不寫入程式、Log 或 Git |
| `OUTPUT_FOLDER_ID` | 指定測試輸出資料夾 | 非密碼，仍不寫入程式、Log 或 Git |

設定檢查必須先全部通過，才可建立任何 Drive 檔案。

## 權限說明

本課新增 Docs 與 Drive 建立、複製及修改測試檔案的權限。Agent 必須說明只使用指定範本與指定測試資料夾，不整理或刪除其他 Drive 檔案。

## `clasp push` 前摘要

摘要列出 Docs／Drive 程式、主要功能、測試入口、新增權限、本課 Git commit，以及「推送不會立即建立文件；執行主要功能時才會建立一份測試文件」。

取得使用者確認後才推送。

## 使用者 UI 驗收順序

工程測試由 Agent 完成。學生只操作設定、主要功能與實際文件驗收：

1. 使用者完成三個必要屬性。
2. 點開 `05_Documents.gs`，選擇 `checkLesson05Settings`。用途是檢查設定；預期 Log 顯示三項設定均已完成。
3. 留在 `05_Documents.gs`，選擇 `createPendingRegistrationDocuments`。用途是處理待建立文件的報名；預期指定資料夾新增一份確認文件。
4. 在 Drive 打開新文件，確認三個範本記號都已換成假報名資料。
5. 展開編輯器下方的「執行記錄」，確認這次主要功能的繁體中文 Log。

## 預期 Log

```text
[開始] 準備建立報名確認文件
[設定] DOC_TEMPLATE_ID=已設定｜OUTPUT_FOLDER_ID=已設定
[成功] 已建立報名確認文件｜建立數量=1
[失敗] 找不到指定輸出資料夾｜未建立文件｜請檢查 OUTPUT_FOLDER_ID
[略過] 這筆報名已有文件｜沒有重複建立
```

Log 不輸出實際 ID、完整文件內容或完整 Email。

## 驗收

- 設定：使用者能從一般 Google URL 找到 ID，並親自在指令碼屬性完成輸入。
- 正常：指定資料夾出現一份內容正確的測試文件。
- 錯誤：Agent 測試證明無效資料夾設定在建立前被拒絕。
- 重複：Agent 測試證明相同報名資料重跑不新增文件。
- 寫回：工作表有文件 ID 與正確狀態。
- 安全：一般資源 ID 只在私人對話與指令碼屬性間傳遞；Log、程式與 Git 沒有屬性值或完整文件內容。

## 使用者檢查點

請使用者說明：「哪一個欄位讓程式知道文件已建立，所以重跑時應該略過？」Agent 再用錯誤測試證據說明 `OUTPUT_FOLDER_ID` 缺漏時如何安全停止。

通過後才進入第 6 課。
