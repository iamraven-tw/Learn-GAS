# 第 3 課：Google Forms 收集資料與資料驗證

## 本課成果

建立活動報名表單並連結同一份練習試算表。Forms 先阻擋明顯格式錯誤；使用者再手動執行 Apps Script 測試，確認空白姓名、錯誤 Email 或不允許的場次不會進入後續處理。本課尚未啟用自動處理。

## 核心概念

1. Google Form 負責收資料，Apps Script 負責再檢查一次。
2. 表單收到回覆，不代表資料已經自動處理完成。
3. 報名編號可以避免同一筆資料被重複處理。

本課主要檔案是 `03_Forms.gs`。表單設定、資料驗證與本課測試集中在同一檔案。

## Agent 實作

- 依 `FORM_ID` 開啟並設定「活動報名表單」，不得每次執行都建立新表單。
- 表單包含姓名、Email 與活動場次。
- Email 欄位加入 Forms 可提供的格式驗證；場次使用固定選項。
- 將表單回覆目的地設為 `SPREADSHEET_ID` 指定的試算表。
- 建立 `validateRegistration_()` 純函式，再對回覆做姓名、Email、場次與空白驗證。
- 建立安全的報名編號與處理狀態，不把真實個資寫入測試。
- 建立以下測試入口：
  - `setupLesson03Form()`
  - `checkLesson03Settings()`
  - `testLesson03Normal()`
  - `testLesson03InvalidEmail()`
  - `testLesson03Repeat()`
- 本課只手動測試處理函式，不建立觸發器。表單送出後的自動 Apps Script 處理留到第 7 課。

## Script Properties

| 名稱 | 用途 | 設定方式 |
|---|---|---|
| `SPREADSHEET_ID` | 沿用第 2 課練習試算表 | 必須已設定 |
| `FORM_ID` | 沿用同一份活動報名表單 | Agent 從編輯網址擷取；使用者自行輸入；Log 只記錄已設定 |

使用者先親自建立一份空白練習表單，再將 Forms「編輯畫面 URL」貼給 Agent。Agent 擷取 ID，並說明它位於 `/forms/d/「表單 ID」/edit`；不能使用提供給填表者的 `/forms/d/e/.../viewform` 網址。Agent 提供可複製的完整 ID，使用者再親自到 Apps Script「專案設定」的「指令碼屬性」，使用「編輯指令碼屬性」及「新增指令碼屬性」填入 `FORM_ID`，最後點擊「儲存指令碼屬性」。

一般表單編輯 URL／ID 可由使用者主動提供給 Agent，但不得寫入程式、測試、Log 或 Git。Agent 預設不操作 Forms UI；只有使用者明確要求時才可協助，而且遠端測試與成果判讀仍由使用者親自完成。

程式必須先開啟既有 `FORM_ID`；屬性缺少或表單無法存取時，停止並提示檢查，不可直接建立另一份掩蓋問題。

## 權限說明

新增 Google Forms 的開啟與修改權限，並繼續使用 Sheets。Agent 必須說明本課不使用 Gmail、Docs、Drive 檔案遍歷、觸發器或 Web App。

## `clasp push` 前摘要

摘要列出 Forms 程式、資料驗證程式、測試入口、manifest 權限差異與本課 Git commit；明確寫「推送本身不會建立表單，使用者之後執行 `setupLesson03Form()` 只會設定 `FORM_ID` 指定的表單」。

取得使用者確認後才推送。

## 遠端測試順序

每次操作前，Agent 都先說明檔案、函式、用途與預期結果：

1. 使用者建立空白練習表單，將編輯畫面 URL 貼給 Agent；Agent 擷取並說明 `FORM_ID` 所在位置。
2. 使用者親自到「專案設定」的「指令碼屬性」，使用「編輯指令碼屬性」及「新增指令碼屬性」輸入 `FORM_ID`，再點擊「儲存指令碼屬性」。
3. 點開 `03_Forms.gs`，執行 `checkLesson03Settings`。
4. 執行 `setupLesson03Form`，確認只設定並沿用指定的一份表單。
5. 執行 `testLesson03Normal`，手動驗證一筆正確資料。
6. 執行 `testLesson03InvalidEmail`，確認錯誤資料沒有進入後續狀態。
7. 執行 `testLesson03Repeat`，確認同一報名編號不重複。
8. 使用者開啟表單預覽，先嘗試明顯錯誤格式，再填寫一筆 `example.com` 假資料。
9. 回到試算表確認原始表單回覆，並查看 Apps Script 執行記錄。
10. Agent 明確提醒：目前只有手動測試；表單送出時自動執行 Apps Script 要等第 7 課。

## 預期 Log

```text
[開始] 準備活動報名表單
[設定] SPREADSHEET_ID=已設定｜FORM_ID=已設定
[成功] 活動報名表單已可使用｜欄位數=3
[失敗] 報名資料驗證失敗｜欄位=Email｜原因=格式不正確｜未進入後續處理
[略過] 報名編號已存在｜沒有重複新增
```

Log 不輸出完整 Form ID、回覆者真實 Email 或整筆原始表單內容。

## 驗收

- 正常：一筆有效假資料通過驗證。
- 錯誤：空白、Email 格式錯誤或非法場次至少有一項實際測試，且沒有後續寫入。
- 重複：相同報名編號重跑只保留一筆業務結果。
- 設定：`SPREADSHEET_ID` 與 `FORM_ID` 都只顯示狀態。
- 可見：表單存在並連結練習試算表。
- 自動化邊界：使用者知道本課只完成收集與手動驗證，自動處理要等第 7 課。

## 使用者檢查點

請使用者說明：「為什麼 Forms 已限制 Email 格式，Apps Script 還要再驗證一次？」並在 Log 中指出被拒絕的欄位與下一個檢查動作。

通過後才進入第 4 課。
