# 第 4 課：Google Sheets 批次處理

## 本課成果

一次讀取所有待處理報名資料，在記憶體中驗證與轉換，再一次寫回狀態；零筆、一筆與多筆都能正確處理，重跑只略過已完成資料。

## 核心概念

1. `getValues()` 一次讀取二維陣列。
2. 純 JavaScript 在記憶體中處理資料，避免迴圈中逐格呼叫 Sheets。
3. `setValues()` 一次寫回相同大小的結果範圍。

## Agent 實作

- 建立安全的欄位遷移函式，將前課資料擴充為共用資料欄位；不得清空既有報名。
- 建立 `processPendingRegistrations()`。
- 將資料讀取、純資料轉換與 Sheets 寫回分開。
- 有效資料標記為待產生文件；無效資料保留中文原因；已處理資料略過。
- 寫回前檢查列數與欄數，避免範圍大小不一致。
- 建立以下測試入口：
  - `checkLesson04Settings()`
  - `testLesson04ZeroRows()`
  - `testLesson04OneRow()`
  - `testLesson04ManyRows()`
  - `testLesson04InvalidRow()`
  - `testLesson04Repeat()`
- 測試資料使用獨立測試區或可回復的假資料，不覆蓋使用者剛填寫的回覆。

## Script Properties

本課沿用 `SPREADSHEET_ID` 與 `FORM_ID`，沒有新增屬性。設定檢查只驗證本課實際需要的 `SPREADSHEET_ID`；Forms 僅在需要回查表單時才驗證 `FORM_ID`。

不得把工作表名稱、試算表 ID 或批次測試資料改成私人硬編碼值。

## 權限說明

本課只使用現有 Sheets 權限，不新增 Gmail、Docs、Drive、觸發器或部署權限。

## `clasp push` 前摘要

摘要列出欄位遷移、批次處理、測試入口、本課 Git commit，以及「不會建立文件、不會建立草稿、不會建立觸發器」。

取得使用者確認後才推送。

## 遠端測試順序

1. 執行 `checkLesson04Settings()`。
2. 執行 `testLesson04ZeroRows()`。
3. 執行 `testLesson04OneRow()`。
4. 執行 `testLesson04ManyRows()`。
5. 執行 `testLesson04InvalidRow()`。
6. 執行 `testLesson04Repeat()`。
7. 在試算表查看有效、無效及已略過資料的狀態。
8. 在編輯器下方展開「執行記錄」。

## 預期 Log

```text
[開始] 準備批次處理報名資料
[設定] SPREADSHEET_ID=已設定
[進度] 已讀取待檢查資料｜筆數=3
[成功] 批次處理完成｜有效=2｜無效=1｜略過=0
[失敗] 資料欄位數與寫入範圍不一致｜未寫入任何結果
[略過] 沒有待處理資料
```

Log 只記錄數量、測試列號或報名編號的非敏感縮寫，不輸出完整 Email。

## 驗收

- 零筆：沒有資料時正常結束，不建立空白業務結果。
- 一筆：一筆有效資料得到正確狀態。
- 多筆：有效與無效資料同批處理。
- 錯誤：範圍或欄位不一致時，在寫回前停止。
- 重複：已處理資料被略過，結果數量不增加。
- 效率：主要處理流程沒有在逐列迴圈中呼叫 `getValue()` 或 `setValue()`。

## 使用者檢查點

請使用者用自己的話說明：「為什麼一次 `getValues()`／`setValues()` 通常比逐格讀寫適合 Apps Script？」並從 Log 找出有效、無效與略過筆數。

通過後才進入第 5 課。
