# 第一個 Sheets 自動化練習

## 完成後會看到什麼

執行 `setupLessonSheet` 後，目前的 Google 試算表會出現一個「活動報名資料」工作表，其中包含兩筆假報名資料。

這個練習刻意不使用外部 API、不建立觸發器，也不部署成公開服務。

## 開始條件

- 共用開發環境關卡已完成。
- 尚無遠端教學專案時，Agent 先顯示建立「活動報名與通知系統」Sheets 綁定專案的摘要；取得使用者確認後才建立。
- 已有教學專案時，Agent 沿用既有專案，不重建、不重問已驗證的 Google 帳號。

## Agent 與使用者操作

1. Agent 在本機準備 [Code.gs](Code.gs)、完成語法與敏感資料檢查，並建立本機 Git commit。
2. Agent 顯示目標專案、待上傳檔案、權限與影響；使用者確認後才由 Agent 執行 `clasp push`。
3. 使用者只在第一次執行時閱讀 Google 顯示的權限內容，並完成授權。
4. 依序執行 `checkLesson01Settings`、`testLesson01Normal`、`testLesson01Error` 與 `testLesson01Repeat`。
5. 回到試算表查看「活動報名資料」，再在編輯器下方展開「執行記錄」。

`SpreadsheetApp.getActiveSpreadsheet()` 會取得這個綁定型專案所屬的試算表；後續建立工作表與寫入儲存格會要求修改該試算表的權限。實際授權畫面的文字可能依帳號與 Google 介面版本不同。

## 成功標準

「活動報名資料」工作表應顯示：

| 姓名 | Email | 活動場次 | 處理狀態 |
|---|---|---|---|
| 小明 | xiaoming@example.com | 上午場 | 待處理 |
| 小美 | xiaomei@example.com | 下午場 | 待處理 |

`testLesson01Error` 應拒絕空白工作表名稱，而且不修改資料。`testLesson01Repeat` 應確認結果維持相同，不會新增另一個同名工作表，也不會在底部重複追加資料。

## 本節要理解的三件事

- `SpreadsheetApp` 是 Apps Script 操作 Google Sheets 的內建服務入口。
- `Sheet` 代表試算表裡的一個工作表分頁。
- `Range` 代表工作表裡的一個儲存格範圍；`setValues()` 接收二維陣列。

## 檢查點

請使用者說出「哪一則 Log 代表開始、哪一則代表完成、哪一則代表沒有重複新增」，並說明工作表、Range 與二維陣列分別對應畫面上的什麼。使用者不需要親自修改程式。

## 常見錯誤

### 找不到 `setupLessonSheet`

先確認程式已儲存，而且函式名稱沒有被改動。重新整理 Apps Script 編輯器後，再查看函式選單。

### 顯示沒有權限

確認正在使用預期的 Google 帳號，並查看錯誤訊息指出的是哪個服務。不要把 OAuth 權杖或完整 Script ID 貼到教學紀錄。

### 工作表沒有變化

先查看編輯器下方的「執行記錄」，確認 `[失敗]` 後面的中文原因。若要追查先前執行，再到左側「執行項目」查看歷史紀錄，並確認目前 `.clasp.json` 對應正確的 Script 專案。
