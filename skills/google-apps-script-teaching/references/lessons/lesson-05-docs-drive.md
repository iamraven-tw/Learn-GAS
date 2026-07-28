# 第 5 課：Google Docs／Drive 產生文件

## 本課成果

根據一筆有效報名資料，從測試範本建立一份確認文件並放入專用 Drive 測試資料夾；文件 ID 寫回工作表，重跑不會建立第二份。

## 核心概念

1. 範本 ID 與輸出資料夾 ID 是環境設定，不是程式碼。
2. 先複製範本，再替換姓名、場次等 placeholder。
3. 把產生結果的 ID 寫回來源資料，可建立冪等性。

## Agent 實作

- 建立 `createRegistrationDocument_()`。
- 從 `DOC_TEMPLATE_ID` 複製範本到 `OUTPUT_FOLDER_ID`。
- 只替換教學用 placeholder，例如 `{{姓名}}`、`{{活動場次}}`、`{{報名編號}}`。
- 使用可辨識但不含完整 Email 的檔名。
- 建立文件成功後才把文件 ID 與狀態批次寫回。
- 若寫回失敗，Log 必須指出已建立的測試文件需要人工檢查，不可假裝整體成功。
- 建立以下測試入口：
  - `checkLesson05Settings()`
  - `testLesson05Normal()`
  - `testLesson05MissingFolder()`
  - `testLesson05Repeat()`
- 錯誤測試使用注入的不存在設定或測試替身，不修改真實屬性。

## 使用者操作

使用者在自己的 Google Drive 建立：

1. 一份只含假資料 placeholder 的 Google Docs 範本。
2. 一個專用的教學輸出資料夾。
3. 在 Apps Script「專案設定 → 指令碼屬性」直接設定兩個 ID。

若 Agent 具備 Google Drive 操作能力，可以在使用者同意後代為建立測試資源；仍不得把 ID 貼進對話或寫入 Git。

## Script Properties

| 名稱 | 用途 | 敏感性 |
|---|---|---|
| `SPREADSHEET_ID` | 讀取報名與寫回文件 ID | 不公開 |
| `DOC_TEMPLATE_ID` | 指定測試文件範本 | 不公開 |
| `OUTPUT_FOLDER_ID` | 指定測試輸出資料夾 | 不公開 |

設定檢查必須先全部通過，才可建立任何 Drive 檔案。

## 權限說明

本課新增 Docs 與 Drive 建立、複製及修改測試檔案的權限。Agent 必須說明只使用指定範本與指定測試資料夾，不整理或刪除其他 Drive 檔案。

## `clasp push` 前摘要

摘要列出 Docs／Drive 程式、測試入口、新增權限、本課 Git commit，以及「推送不會立即建立文件；執行正常測試時才會建立一份測試文件」。

取得使用者確認後才推送。

## 遠端測試順序

1. 使用者完成三個必要屬性。
2. 執行 `checkLesson05Settings()`。
3. 執行 `testLesson05Normal()`。
4. 在指定 Drive 測試資料夾打開新文件，確認 placeholder 已替換。
5. 執行 `testLesson05MissingFolder()`，確認錯誤情境沒有建立文件。
6. 執行 `testLesson05Repeat()`，確認資料夾中仍只有一份對應文件。
7. 查看編輯器下方的「執行記錄」。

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

- 正常：指定資料夾出現一份內容正確的測試文件。
- 錯誤：無效資料夾設定在建立前被拒絕。
- 重複：相同報名資料重跑不新增文件。
- 寫回：工作表有文件 ID 與正確狀態。
- 安全：Log、程式與 Git 沒有屬性值或完整文件內容。

## 使用者檢查點

請使用者說明：「哪一個欄位讓程式知道文件已建立，所以重跑時應該略過？」並指出哪則 Log 提醒檢查 `OUTPUT_FOLDER_ID`。

通過後才進入第 6 課。
