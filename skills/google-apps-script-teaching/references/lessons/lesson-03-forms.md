# 第 3 課：Google Forms 收集資料與資料驗證

## 本課成果

建立活動報名表單並連結同一份練習試算表；有效資料可進入處理流程，空白姓名、錯誤 Email 或不允許的場次會被中文驗證訊息拒絕。

## 核心概念

1. Google Form 負責收集，Apps Script 仍需在伺服器端再次驗證。
2. 表單回覆是一筆輸入，不等於已完成處理。
3. 穩定的報名編號可避免同一筆資料被重複處理。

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
- 本課先手動測試處理函式，不建立觸發器。

## Script Properties

| 名稱 | 用途 | 設定方式 |
|---|---|---|
| `SPREADSHEET_ID` | 沿用第 2 課練習試算表 | 必須已設定 |
| `FORM_ID` | 沿用同一份活動報名表單 | 使用者直接在專案設定輸入；只記錄已設定 |

使用者先建立一份空白練習表單，再從表單網址辨識 ID，直接輸入 Apps Script「專案設定 → 指令碼屬性」，不要貼進對話。若 Agent 具備 Google Forms 介面操作能力，可以在使用者同意後代為建立空白表單，但實際 ID 仍不得出現在對話、Log 或 Git。

程式必須先開啟既有 `FORM_ID`；屬性缺少或表單無法存取時，停止並提示檢查，不可直接建立另一份掩蓋問題。

## 權限說明

新增 Google Forms 的開啟與修改權限，並繼續使用 Sheets。Agent 必須說明本課不使用 Gmail、Docs、Drive 檔案遍歷、觸發器或 Web App。

## `clasp push` 前摘要

摘要列出 Forms 程式、資料驗證程式、測試入口、manifest 權限差異與本課 Git commit；明確寫「推送本身不會建立表單，使用者之後執行 `setupLesson03Form()` 只會設定 `FORM_ID` 指定的表單」。

取得使用者確認後才推送。

## 遠端測試順序

1. 執行 `checkLesson03Settings()`。
2. 執行 `setupLesson03Form()`，確認只設定並沿用指定的一份表單。
3. 執行 `testLesson03Normal()`。
4. 執行 `testLesson03InvalidEmail()`，確認錯誤資料沒有進入後續狀態。
5. 執行 `testLesson03Repeat()`，確認同一報名編號不重複。
6. 使用者在表單填寫一筆 `example.com` 假資料。
7. 回到試算表與執行記錄確認結果。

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

## 使用者檢查點

請使用者說明：「為什麼 Forms 已限制 Email 格式，Apps Script 還要再驗證一次？」並在 Log 中指出被拒絕的欄位與下一個檢查動作。

通過後才進入第 4 課。
