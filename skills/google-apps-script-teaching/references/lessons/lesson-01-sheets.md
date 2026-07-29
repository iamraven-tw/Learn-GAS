# 第 1 課：Google Sheets 基礎讀寫

## 本課成果

建立「活動報名與通知系統」的綁定型試算表專案；使用者在 Apps Script UI 執行一次真正的初始化動作、查看 Log，並回到試算表確認「活動報名資料」工作表與兩筆假資料。Agent 的工程測試證明重跑不會增加重複資料。

## 開始條件

- 共用開發環境關卡已完成。
- 本機專案目錄、Git、專案內 `clasp`、Apps Script API 與 OAuth 已驗證。
- 尚未建立教學用遠端專案時，Agent 必須先顯示建立摘要並取得確認，才可使用目前版本 `clasp create --help` 支援的語法建立 `sheets` 專案。
- 已有教學專案時，先核對綁定類型與本機 `.clasp.json`，不得重建。

建立遠端專案與 `clasp push` 是兩個不同確認點；可以在同一份摘要中一次說明，但未獲明確同意前都不得執行。

## 學習重點

1. 從 Google Sheets 開啟這份試算表綁定的 Apps Script 專案。
2. 用白話理解函式（function）是 Agent 寫好的一個「有名字的動作」。
3. 理解程式由 Agent 撰寫與推送；使用者不需要手寫程式，只需要能在函式選單找到 Agent 指定的函式。
4. 親自完成一次真正的「選擇初始化函式 → 按下執行 → 必要時完成授權 → 閱讀執行記錄 → 回到 Sheets 檢查成果」。
5. 知道 `SpreadsheetApp`、`Sheet` 與 `Range` 分別代表試算表服務、工作表分頁與儲存格範圍；不要求背誦語法或二維陣列格式。

本課不介紹專案總覽、檔案管理、執行項目、觸發條件或部署介面。這些介面只有在後續課程實際需要時才教。

## 本課檔案

- `00_Log.gs`：放共用的繁體中文 Log 功能。
- `01_Sheets.gs`：放 Sheets 功能及第一課測試。

第一課只使用這兩個程式檔，不把所有內容放進單一 `Code.gs`，也不為每個測試建立新檔案。使用者執行初始化前先點開 `01_Sheets.gs`；函式選單仍屬於整個專案。

## 給使用者的第一段說明

Agent 在第一次請使用者執行必要函式前，只說：

> 函式（function）可以先想成一個「有名字的動作」。程式已經由 Agent 寫好，你只要先在左側「檔案」選擇 Agent 指定的檔案，再到畫面上方選擇函式名稱，最後按「執行」。

接著直接指出上方函式選單與「執行」按鈕，不展開說明程式語法。

學生只需要操作 `setupLessonSheet`。其餘函式是 Agent 的工程測試入口：

| 檔案 | 函式 | 用途 | 預期結果 |
|---|---|---|---|
| `01_Sheets.gs` | `setupLessonSheet` | 學生執行：建立本課工作表。 | 工作表出現兩筆練習資料。 |
| `01_Sheets.gs` | `checkLesson01Settings` | Agent 測試：檢查本課設定。 | Log 顯示本課不需要 Script Properties。 |
| `01_Sheets.gs` | `testLesson01Normal` | Agent 測試：驗證正常情況。 | 工作表內容符合預期。 |
| `01_Sheets.gs` | `testLesson01Error` | Agent 測試：驗證錯誤情況。 | 安全停止，資料沒有改變。 |
| `01_Sheets.gs` | `testLesson01Repeat` | Agent 測試：驗證重複執行。 | 工作表仍只有兩筆練習資料。 |

## Agent 實作

- 建立最小 `src/appsscript.json`，使用 V8 runtime 與使用者時區。
- 在 `00_Log.gs` 建立共用中文 Log 輔助函式。
- 在 `01_Sheets.gs` 建立 `setupLessonSheet()`，安全建立或沿用「活動報名資料」。
- 只更新本課需要的標題與兩筆 `example.com` 假資料。
- 在 `01_Sheets.gs` 建立以下測試入口：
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

## 使用者 UI 驗收順序

工程測試由 Agent 在學生操作前完成。以下只保留學生真正會用到的流程：

1. 從 Google Sheets 開啟綁定的 Apps Script 專案。
2. Agent 用一句話說明什麼是函式，並指出畫面上方的函式選單與「執行」按鈕。
3. Agent 說明 `setupLessonSheet` 的用途與預期結果；使用者在左側「檔案」選擇 `01_Sheets.gs`，再到上方函式選單選擇 `setupLessonSheet`，最後按「執行」，第一次需要時完成 OAuth 授權。
4. 查看這次操作的執行記錄。
5. 回到試算表查看「活動報名資料」與兩筆假資料。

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

- 概念：使用者能用自己的話說明函式是什麼。
- UI：使用者能從 Sheets 開啟 Apps Script，點開 `01_Sheets.gs`，親自在上方函式選單選擇函式、按下「執行」，並找到編輯器下方的執行記錄。
- 正常：工作表顯示兩筆預期假資料。
- 錯誤：Agent 測試證明空白名稱被拒絕，原資料不變。
- 重複：Agent 測試證明連續執行兩次仍只有兩筆假資料。
- 設定：明確確認本課不需要屬性，也沒有硬寫私人 ID。
- 可診斷：執行記錄包含 `[開始]`、`[設定]`、`[成功]`、`[失敗]` 與 `[略過]`。

## 使用者檢查點

請使用者查看剛才的初始化結果，接著指出：

1. 編輯器下方哪一則 Log 證明版面已建立。
2. Google Sheets 中哪個畫面證明實際結果有兩筆資料。

通過後才進入第 2 課。
