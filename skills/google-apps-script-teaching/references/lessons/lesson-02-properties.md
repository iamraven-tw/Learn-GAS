# 第 2 課：Script Properties 與設定檢查

## 本課成果

把練習試算表 ID 放進 Apps Script 的 Script Properties；程式從設定開啟試算表，缺少設定時以中文停止，不把 ID 寫進原始碼。

## 核心概念

1. 程式碼描述行為，Script Properties 保存每個專案不同的設定。
2. Script Properties 是字串鍵值，不是專業秘密管理系統。
3. 程式應先檢查設定，再進行任何遠端讀寫。

## Agent 實作

- 建立集中式 `getScriptConfig_()` 與 `validateRequiredProperties_()`。
- 建立 `openCourseSpreadsheet_()`，只從設定取得 `SPREADSHEET_ID`。
- 將第 1 課後續讀寫改成可明確使用設定指定的試算表。
- 建立以下測試入口：
  - `checkLesson02Settings()`
  - `testLesson02Normal()`
  - `testLesson02MissingSetting()`
  - `testLesson02Repeat()`
- 錯誤測試向純設定驗證函式注入缺少屬性的物件，不刪除使用者已設定的真實值。
- 程式、測試與 Log 都不得包含實際試算表 ID。

## 使用者操作

使用者只在 Apps Script 編輯器完成：

1. 開啟「專案設定」。
2. 在「指令碼屬性」新增 `SPREADSHEET_ID`。
3. 從自己的練習試算表網址辨識 ID，直接貼入屬性值。
4. 儲存後不要把該值貼進對話或截圖公開。

Agent 應用畫面位置與範例網址結構說明如何辨識 ID，但不得要求使用者回傳實際值。

## Script Properties

| 名稱 | 用途 | 敏感性 | Log |
|---|---|---|---|
| `SPREADSHEET_ID` | 指定本課共用試算表 | 不是密碼，但不公開 | 只顯示已設定／未設定 |

同時說明未來的 `FORM_ID`、`DOC_TEMPLATE_ID`、`OUTPUT_FOLDER_ID`、`TEST_EMAIL`、API Key 與第三方 Token 都採同一原則。Google 密碼與 OAuth Token 永遠不得存入。

## 權限說明

本課仍只讀寫指定的練習試算表。`SpreadsheetApp.openById()` 會要求存取該試算表；不新增 Gmail、Forms、Docs、觸發器或部署權限。

## `clasp push` 前摘要

Agent 顯示本課設定讀取檔、調整過的 Sheets 檔、測試入口、Git commit 與權限差異。實際 `SPREADSHEET_ID` 不出現在摘要。

取得使用者確認後才推送。

## 遠端測試順序

1. 使用者完成 `SPREADSHEET_ID` 設定。
2. 執行 `checkLesson02Settings()`，只確認已設定。
3. 執行 `testLesson02Normal()`，確認能開啟正確試算表。
4. 執行 `testLesson02MissingSetting()`，確認注入的缺漏設定被拒絕。
5. 執行 `testLesson02Repeat()`，確認重複讀取不改變資料。
6. 查看編輯器下方的「執行記錄」。

## 預期 Log

```text
[開始] 準備檢查第 2 課設定
[設定] SPREADSHEET_ID=已設定
[成功] 已從 Script Properties 開啟練習試算表
[失敗] 缺少必要的指令碼屬性｜名稱=SPREADSHEET_ID｜未執行資料寫入
[略過] 設定已驗證｜重複檢查不會改變資料
```

## 驗收

- 正常：程式能從設定開啟正確試算表。
- 錯誤：缺少設定的測試會停止，而且沒有資料寫入。
- 重複：設定檢查可重跑，不改變 Script Properties 或工作表。
- 安全：原始碼、Git diff 與 Log 都沒有實際 ID。
- 可診斷：使用者能在執行記錄指出「已設定」與「未設定」的差異。

## 使用者檢查點

請使用者用自己的話回答：「為什麼 Spreadsheet ID 不應直接寫在程式碼中？」並指出日後 API Key 應放在哪裡、哪裡絕對不能放。

通過後才進入第 3 課。
