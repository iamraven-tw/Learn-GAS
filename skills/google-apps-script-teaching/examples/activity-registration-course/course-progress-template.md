# 活動報名與通知系統：課程進度

## 專案資訊

- 本機專案：學生專案根目錄（不記錄私人絕對路徑）
- 專案類型：Google Sheets 綁定型 Apps Script
- Git 分支：由 Agent 填入
- 遠端專案：已確認／未確認
- 共用開發環境關卡：已確認／待確認（不列入課次）
- 最近檢查日期：YYYY-MM-DD

本文件不得記錄 Script ID、Deployment ID、Spreadsheet ID、Form ID、Folder ID、Email、Token 或其他私人資料。

本檔由第二階段模板工具第一次自動建立；已存在時絕不覆寫。Agent 在每次可驗證的狀態轉換後，使用受控進度工具更新，不要求學生手動維護。

## 進度

| 課次 | 狀態 | 本機 commit | 遠端證據 | 技能模板 | 下一個檢查點 |
|---|---|---|---|---|---|
| 1. Sheets 基礎讀寫 | `not_started` | — | — | `pending` | 建立兩筆假資料 |
| 2. Script Properties | `not_started` | — | — | `pending` | 驗證設定缺漏 |
| 3. Forms 與驗證 | `not_started` | — | — | `pending` | 測試有效與無效回覆 |
| 4. Sheets 批次處理 | `not_started` | — | — | `pending` | 測試零筆、一筆與多筆 |
| 5. Docs／Drive | `not_started` | — | — | `pending` | 建立且不重複建立文件 |
| 6. Gmail 測試郵件 | `not_started` | — | — | `pending` | 真實寄出一封且不重複寄送 |
| 7. 觸發器 | `not_started` | — | — | `pending` | 驗證兩種真實觸發 |
| 8. Web App／Webhook | `not_started` | — | — | `pending` | 驗證實際網址與重送 |

「技能模板」只記錄 Learn-GAS `templates/catalog.json` 中的公開模板狀態。只有本課所有完成門檻已通過，並把完整累積程式收錄為 `templates/activity-registration/lesson-XX` 後，才能從 `pending` 改成 `validated`；不得記錄私人路徑或資源 ID。

## 最近一次驗收

- 課次：尚未開始
- Agent 正常測試：未執行
- Agent 錯誤測試：未執行
- Agent 重複執行測試：未執行
- Script Properties：未檢查
- 繁體中文 Log：未檢查
- 使用者真實 UI 驗收：未執行
- 可見結果：未檢查
- 使用者檢查點：未完成

## 阻塞紀錄

沒有阻塞時填寫「無」。發生錯誤時只記錄不含個資的摘要、重現函式及下一個假設；完整依全域除錯流程處理。
