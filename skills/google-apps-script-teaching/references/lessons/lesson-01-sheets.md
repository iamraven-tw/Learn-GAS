# 第 1 課：Google Sheets 基礎讀寫

## 本課成果

建立「活動報名與通知系統」的綁定型試算表專案；執行測試後出現「活動報名資料」工作表與兩筆假資料，重跑不會增加重複資料。

## 開始條件

- 第 0 課已完成。
- 本機專案目錄、Git、專案內 `clasp`、Apps Script API 與 OAuth 已驗證。
- 尚未建立教學用遠端專案時，Agent 必須先顯示建立摘要並取得確認，才可使用目前版本 `clasp create --help` 支援的語法建立 `sheets` 專案。
- 已有教學專案時，先核對綁定類型與本機 `.clasp.json`，不得重建。

建立遠端專案與 `clasp push` 是兩個不同確認點；可以在同一份摘要中一次說明，但未獲明確同意前都不得執行。

## 核心概念

1. `SpreadsheetApp` 是操作 Google Sheets 的入口。
2. `Sheet` 是試算表中的工作表分頁。
3. `Range` 是儲存格範圍；`setValues()` 使用二維陣列一次寫入。

## Agent 實作

- 建立最小 `src/appsscript.json`，使用 V8 runtime 與使用者時區。
- 建立共用中文 Log 輔助函式。
- 建立 `setupLessonSheet()`，安全建立或沿用「活動報名資料」。
- 只更新本課需要的標題與兩筆 `example.com` 假資料。
- 建立以下測試入口：
  - `testLesson01Normal()`
  - `testLesson01Error()`
  - `testLesson01Repeat()`
  - `checkLesson01Settings()`
- 錯誤測試使用空白工作表名稱或注入的無效輸入，不刪除真實試算表。
- 重複測試執行兩次後，確認工作表只有一份、標題一列、資料兩列。

## Script Properties

本課沒有必要的 Script Properties。`checkLesson01Settings()` 必須輸出：

```text
[設定] 本課不需要 Script Properties｜未在程式中硬寫私人 ID 或秘密
```

這個檢查點是為了建立習慣，不為了形式製造無用途屬性。第 2 課才正式設定 `SPREADSHEET_ID`。

## 權限說明

本課只需要讀寫練習試算表。第一次執行時，Agent 先說明 `SpreadsheetApp` 會修改哪一份練習檔案；不需要 Gmail、Drive 全域檔案整理、觸發器或 Web App 權限。

## `clasp push` 前摘要

摘要必須列出：

- 遠端目標是新建或既有的「活動報名與通知系統」試算表綁定專案。
- 待推送的 manifest、Log 與 Sheets 程式。
- 本課只更新程式，不建立觸發器、不部署、不寄信。
- 本課本機 Git commit。

取得使用者確認後才推送。

## 遠端測試順序

1. 執行 `checkLesson01Settings()`。
2. 執行 `testLesson01Normal()`。
3. 查看試算表的「活動報名資料」。
4. 執行 `testLesson01Error()`，確認沒有新增資料。
5. 執行 `testLesson01Repeat()`，確認結果仍只有兩筆。
6. 展開編輯器下方的「執行記錄」逐行閱讀。

## 預期 Log

```text
[開始] 準備建立活動報名資料工作表
[設定] 本課不需要 Script Properties｜未在程式中硬寫私人 ID 或秘密
[成功] 已完成活動報名資料工作表｜資料筆數=2
[失敗] 工作表名稱不可空白｜未寫入任何資料
[略過] 工作表已符合本課內容｜沒有新增重複資料
```

Log 不輸出試算表 ID 或使用者帳號。

## 驗收

- 正常：工作表顯示兩筆預期假資料。
- 錯誤：空白名稱被拒絕，原資料不變。
- 重複：連續執行兩次仍只有兩筆假資料。
- 設定：明確確認本課不需要屬性，也沒有硬寫私人 ID。
- 可診斷：執行記錄包含 `[開始]`、`[設定]`、`[成功]`、`[失敗]` 與 `[略過]`。

## 使用者檢查點

請使用者指出「工作表、Range 與二維陣列」分別對應畫面上的什麼，並用自己的話說明哪一則 Log 證明沒有重複新增資料。

通過後才進入第 2 課。
