# 第 7 課：表單觸發器與時間觸發器

## 本課成果

表單送出後可自動驗證新報名，時間觸發器可定期批次處理待辦資料；兩種觸發器各成功執行一次，重複事件不會產生重複文件或測試郵件。

## 核心概念

1. 安裝型觸發器會以建立者帳號的權限執行。
2. 表單提交事件提供事件物件；時間觸發器沒有表單事件資料。
3. 觸發器可能重試或重複發生，業務函式必須保持冪等。

## Agent 實作

- 建立簡短入口：
  - `onRegistrationFormSubmit(e)`
  - `processPendingRegistrationsByTimer()`
- 入口只做事件解析、中文 Log 與呼叫既有業務函式。
- 建立 `setupLesson07FormTrigger()` 與 `setupLesson07TimeTrigger()`。
- 建立前使用 `ScriptApp.getProjectTriggers()` 比對 handler 與事件類型，避免重複建立。
- 時間觸發器頻率採低風險教學預設，並在確認摘要中顯示；不得建立每分鐘高頻排程。
- 建立以下測試入口：
  - `checkLesson07Settings()`
  - `testLesson07FormEvent()`
  - `testLesson07MissingEvent()`
  - `testLesson07TriggerDeduplication()`
  - `testLesson07TimerHandler()`
- 手動測試使用假的事件物件；程式呼叫 `FormResponse.submit()` 或寫入 Sheet 不可當作真實觸發證據，必須由使用者實際提交一次表單。

## Script Properties

| 名稱 | 用途 | 敏感性 |
|---|---|---|
| `SPREADSHEET_ID` | 建立 Sheets 表單提交觸發器 | 不公開 |
| `FORM_ID` | 核對教學表單 | 不公開 |
| `TEST_EMAIL` | 時間觸發器唯一允許的測試收件人 | 個人資料 |
| `PROCESSING_BATCH_SIZE` | 限制時間觸發器每次處理筆數 | 否 |

`PROCESSING_BATCH_SIZE` 缺少時可使用文件化的小批次預設值；格式不是正整數時必須拒絕執行，不可無限制處理。時間觸發器可能寄信時，`TEST_EMAIL` 必須已設定，而且不得改用表單填寫者的 Email。

## 權限說明

本課新增 Script service 的觸發器管理權限，並沿用 Sheets、Forms、Docs、Drive 與 Gmail 寄送權限。Agent 必須說明觸發器會以建立者帳號執行，並可能在使用者不看畫面時修改測試資料或寄送測試郵件。觸發器仍只能寄到 `TEST_EMAIL`，不得寄給表單填寫者。

## 兩個確認點

1. `clasp push`：只更新觸發器程式，取得確認後才推送。
2. 建立觸發器：顯示 handler、事件來源、執行帳號、時區、頻率、每次最多處理筆數與可能寄送的測試郵件數，取得另一次明確確認後才建立。

建立表單觸發器與時間觸發器可以分兩次確認，讓使用者每次只接受一種自動行為。刪除或重建觸發器也需要確認。

## 遠端測試順序

1. 執行 `checkLesson07Settings()`。
2. 執行 `testLesson07FormEvent()`。
3. 執行 `testLesson07MissingEvent()`。
4. 執行 `testLesson07TimerHandler()`。
5. 執行 `testLesson07TriggerDeduplication()`，確認設定函式重跑不增加同類觸發器。
6. 使用者確認後建立表單提交觸發器。
7. 使用者實際提交一筆假表單資料。
8. 使用者確認後建立時間觸發器，等待一次合理的實際排程執行。
9. 手動測試的 Log 看編輯器下方「執行記錄」；實際背景觸發結果改到左側「執行項目」查看。

## 預期 Log

```text
[開始] 收到表單提交事件
[設定] PROCESSING_BATCH_SIZE=已設定
[成功] 已完成表單提交處理｜新增業務結果=1
[失敗] 缺少表單事件資料｜未執行後續處理
[略過] 相同類型觸發器已存在｜未重複建立
[成功] 時間批次處理完成｜處理=2｜寄送=1｜略過=1
```

Log 不輸出觸發器 ID、完整事件物件或真實回覆內容。

## 驗收

- 正常：假的表單事件與手動時間入口都通過。
- 錯誤：缺少事件物件時停止。
- 重複：設定函式重跑不增加同類觸發器；重複事件不建立重複文件或測試郵件。
- 真實事件：表單觸發器與時間觸發器各有一次成功的「執行項目」紀錄。
- 時區：專案時區與使用者預期一致。
- 背景除錯：使用者知道背景觸發器要看左側「執行項目」。

## 使用者檢查點

請使用者說明：「手動測試成功，為什麼還不能證明觸發器真的有執行？」並指出實際背景觸發器應到哪裡查看失敗紀錄。

通過後才進入第 8 課。
