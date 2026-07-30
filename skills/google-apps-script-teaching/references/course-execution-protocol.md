# 活動報名與通知系統：教學執行協定

## 用途

本文件把八課學習路線轉成 AI Agent 可以逐步執行的狀態機。選擇教學模式後，Agent 先讀本文件，再只讀取目前課次的教案；不要一次把八課內容全部丟給初學者。

共用開發環境關卡由 `google-apps-script-project-development` 處理，不列入課程進度。本文件適用於第二階段第 1 至第 8 課。

## 固定專案

- 專案名稱：`活動報名與通知系統`
- 預設本機目錄：作業系統「文件」資料夾下的 `GoogleAppsScript/activity-registration`
- 統一課程進度：作業系統「文件」資料夾下的 `GoogleAppsScript/learn-gas-course/docs/course-progress.md`
- 專案類型：綁定 Google Sheets 的 Apps Script 專案
- 教學資料：假姓名、`example.com` 測試信箱及測試場次
- 第一版限制：不使用付費 Workspace、進階服務、標準 Google Cloud 專案或外部付費 API

所有課程都沿用同一個本機 Git repository、同一個遠端 Apps Script 專案、同一份練習試算表與同一套報名資料。不得為每一課重新建立互不相關的專案。

第一次準備這份練習試算表時，取得遠端建立確認後，由 Agent 直接以最終教材名稱建立。不要把「建立空白試算表」與「重新命名」拆成學生步驟。Agent 建立並驗證綁定的 Apps Script 專案後，立即在目前的私人教學對話提供可點擊的 Apps Script 編輯器網址，讓學生直接開啟；不得另外顯示原始 Script ID，也不得把網址寫入教材、Log、課程進度或 Git。使用者從開啟已命名的練習試算表、完成必要設定與真實 UI 操作開始學習。

## 必要 UI 操作

已驗收模板的取用、程式維護與工程測試由 Agent 執行；使用者不需要手寫、貼上、重新生成程式或逐項執行測試函式。教學只涵蓋活動報名與通知系統實際會用到的 UI，並由使用者親自完成必要設定、授權、真實操作與成果驗證：

| UI 區域 | 使用者要學會的操作 | 主要課次 |
|---|---|---|
| 上方函式選單、`執行` | 第一次需要時執行必要的初始化、設定檢查或主要功能；不逐項執行工程測試 | 有必要函式的課次 |
| 編輯器下方的 `執行記錄` | 閱讀代表性操作的繁體中文 Log，出錯時複製文字 | 有手動函式的課次 |
| 左側 `執行項目` | 追查背景觸發器、網頁應用程式與 Webhook 執行結果 | 第 7、8 課 |
| `專案設定`、`指令碼屬性` | 使用 `編輯指令碼屬性`、`新增指令碼屬性`與`儲存指令碼屬性`安全輸入設定 | 第 2 課起 |
| `觸發條件` | 使用 `新增觸發條件`建立、查看、驗證及刪除表單與時間觸發器 | 第 7 課 |
| `部署`、`新增部署作業`、`管理部署作業` | 理解 `執行身分`與`誰可以存取`，取得實際網址並封存測試 deployment | 第 8 課 |

Agent 每次只教目前步驟真的會操作的 UI；未使用的專案總覽、檔案管理、執行項目、觸發條件或部署介面不提前要求學習。Agent 預設不操作使用者的電腦或瀏覽器 UI，只有使用者明確要求時才可協助，而且不能代替使用者完成授權、具外部影響的確認或 Google 服務中的最終成果判讀。

所有 UI 引導都假設使用者沒有程式語言基礎。使用短句，一次只要求一個動作；先說要找哪個畫面，再說要按哪裡，最後只補一個成功判斷方式。

只要要求使用者開啟、切換或操作任何網頁，Agent 必須在同一則指示提供已核對且可點擊的目標連結。每次從 Apps Script 切換到 Sheets、Forms、Docs、Drive、Gmail、Web App 或其他網站驗收時，都要再次附上目的地連結；尚未取得或無法核對連結時先處理連結，不得要求使用者自行尋找頁面。

## 專案演進

Agent 依課程需要逐步增加檔案，不要求初學者理解所有檔案：

```text
activity-registration/
├── README.md
├── .gitignore
├── .claspignore
├── package.json
├── package-lock.json
├── src/
│   ├── appsscript.json
│   ├── 00_Log.gs
│   ├── 01_Sheets.gs
│   ├── 02_Config.gs
│   ├── 03_Forms.gs
│   ├── 04_Batch.gs
│   ├── 05_Documents.gs
│   ├── 06_Gmail.gs
│   ├── 07_Triggers.gs
│   └── 08_WebApp.gs
└── tests/
    └── README.md
```

這條初學路線使用 Apps Script 原生 `.gs` 檔，避免先加入 TypeScript 編譯負擔；程式仍需拆分、加入繁體中文註解並保留可測試的純函式。實際專案需要工程化時再改用 TypeScript。

拆檔以功能為單位，不把全部程式放進單一檔案，也不為每個小函式或測試案例建立新檔案。共用 Log 放在 `00_Log.gs`，各課功能與其測試輔助函式集中在對應的 `01_` 至 `08_` 檔案。需要多個測試案例時，優先提供一個給 Agent 使用的測試總入口；內部測試函式以底線結尾，標示為 private，不把測試入口當成學生操作。

## 課程進度狀態

Agent 在獨立課程工作區的 `docs/course-progress.md` 只記錄不含私人 ID 或個資的狀態：

學員選擇第二階段時，Agent 執行 `scripts/update_course_progress.py --select-phase 2`；工具會在第一次自動建立涵蓋兩階段的統一進度，已有檔案就完整保留。之後每次有證據的狀態轉換都以 `--phase 2` 更新；切換第一階段時不清除第二階段紀錄。學生不需要手動建立或編輯本檔；單純下載技能包不會自行執行程式。

| 狀態 | 意義 |
|---|---|
| `not_started` | 尚未開始 |
| `local_ready` | 本機程式與測試通過，已有本機 Git commit |
| `awaiting_push_confirmation` | 已顯示推送摘要，等待使用者確認 |
| `ui_validation` | 已推送且 Agent 工程測試通過，正在進行學生真實 UI 驗收 |
| `blocked` | 發現錯誤，留在本課依全域除錯流程處理 |
| `completed` | 可見結果、Log、測試與檢查點都有證據 |

不得只因檔案已建立、`clasp push` 沒有報錯或編輯器已出現程式，就把課程標記為 `completed`。

每次開始教學時，Agent 依序檢查：

1. 統一課程工作區 `docs/course-progress.md` 的第二階段記錄。
2. Git 最新 commit 與工作目錄是否乾淨。
3. 本機目前存在的課程檔案。
4. `clasp status` 顯示的待推送檔案。
5. 上一課是否已有遠端可見結果與測試證據。

如果記錄與實際狀態不一致，以可驗證的本機與遠端證據為準，修正記錄後才繼續。

## 每課固定對話循環

### A. 開場

Agent 只告訴使用者三件事：

1. 目前是第幾課。
2. 完成後會看到什麼。
3. 這一步由 Agent 寫與測什麼，以及使用者稍後要在哪個 UI 親自使用並驗收。

不要一開始貼出整課程式、八課列表或大量背景知識。

### B. 本機實作

Agent：

1. 檢查 Git 狀態與上一課成果。
2. 查 `templates/catalog.json`。目前課次已有 `validated` 累積快照時，使用 `scripts/materialize_template.py` 直接取用；不得依教案重新生成。
3. 目前課次仍為 `pending` 時，只有使用者明確要求維護 Learn-GAS 來源儲存庫，才只修改本課需要的程式、測試與文件；一般學習流程必須停止並回報模板尚未發布。
4. 確認統一課程進度已由選階段流程建立；已有進度時不得用空白範本覆寫。
5. 加入必要的繁體中文註解。
6. 執行語法、格式、本機可執行測試與 `clasp status`。
7. 搜尋憑證、Token、私人 ID、真實 Email 及其他個資。
8. 通過後只提交本課變更，建立本機 Git commit。
9. 使用 `scripts/update_course_progress.py --phase 2` 記錄 `local_ready` 或下一個實際狀態；不得手動填入私人 ID、網址、Email、秘密或私人絕對路徑。

如果測試失敗，使用 `google-apps-script-debugging`，不得先要求使用者推送試試看。

### C. Script Properties 檢查

每課都要有 Script Properties 檢查點，但不得為了形式建立沒有用途的屬性：

- 本課需要新屬性：列出名稱、用途、敏感性與設定位置。
- 本課沿用既有屬性：驗證「已設定／未設定」，不輸出值。
- 本課不需要屬性：明確記錄「本課沒有必要的 Script Properties」，並確認程式沒有硬寫私人 ID 或秘密。

第一次要求使用者設定 Form ID、Spreadsheet ID、Document ID、Folder ID 或其他 Google 資源 ID 前，Agent 必須先說明原因：ID 是讓程式找到同一份 Google 資源的「門牌號碼」；放在指令碼屬性可讓可變設定與程式碼分開、換資源時不必改程式，並避免私人 ID 進入原始碼、Log 或 Git。說明完成後才進入 UI 填寫，不得只丟出屬性名稱與值。

實際值只由使用者在 Apps Script 輸入：左側點擊「專案設定」，找到「指令碼屬性」，依序使用「編輯指令碼屬性」、「新增指令碼屬性」及「儲存指令碼屬性」。一般 Google 資源 URL／ID 等非敏感設定，可由使用者主動貼給 Agent 協助擷取與整理；Agent 要說明 ID 位於 URL 的哪一段。API Key、Token、密碼及其他敏感值不得要求使用者貼進對話，只提供屬性名稱讓使用者自行輸入。Log、Git 與測試一律不得保存實際值。

### D. `clasp push` 確認

每一課的程式都必須先完成本機驗證與 commit，才可提出推送確認。Agent 先在內部核對：

- 本機專案絕對路徑。
- 遠端專案名稱與綁定類型；除了首次建立教學專案時已交付的可點擊編輯器網址，Script ID 只在本機核對，不逐字顯示。
- 本課 Git commit。
- `clasp status` 的待推送檔案摘要。
- 新增或改變的 Google 服務與 OAuth 權限。
- 明確寫出「只更新程式，不會部署、不會建立觸發器、不會寄信」，或列出真正會發生的其他影響。

對初學者不要先展示上述工程清單。第一次出現 `clasp` 時，以目前教材名稱代入以下說法：

> 教學範例程式已經寫好了。接下來我會使用 `clasp` 套件，把寫好的程式送到「教材名稱」的 Apps Script。`clasp` 套件是 Agent 用來把電腦裡寫好的程式送到 Google Apps Script 的小工具，你不需要操作它。這一步只會放入程式，不會執行程式、寄信、建立觸發器或部署。你同意我現在推送嗎？

後續再次推送時可以省略 `clasp` 的重複解釋，但仍要用短句說明目標教材與本次影響。只有使用者追問技術細節時，才顯示 commit、路徑、檔案與權限摘要。

沒有使用者明確同意，不得執行 `clasp push`。確認只適用於當次摘要；後續課程需再次確認。

### E. 使用者 UI 驗收

推送並完成 Agent 工程測試後，Agent 引導使用者本人完成下列 UI 操作：

1. Agent 在同一則回覆一次說完「重新整理已開啟的 Apps Script 編輯器」及下一個真實操作，不得停在重新整理後要求使用者先回覆「已重整」。下一步是必要函式時，接著一次說完：等左側「檔案」重新載入 → 選擇指定檔案 → 選擇指定函式 → 按「執行」；已有日常入口時，改附 Google App 連結與選單／按鈕位置。
2. 第一次執行前，用一句話說明函式（function）是 Agent 寫好的一個「有名字的動作」。
3. 若下一步是必要函式，Agent 先說明檔案、函式、用途與預期結果；若已有自訂選單、按鈕或表單，直接使用日常入口。
4. 下一步是必要函式時，合併操作使用固定句型：「請先重新整理 Apps Script 編輯器，等左側『檔案』重新載入後，選擇 `<檔案名稱>`，再到上方函式選單選擇 `<函式名稱>`，最後按『執行』。」不得只說「選擇函式」而省略重新整理與檔案位置。
5. 使用者依序完成上述操作；函式選單屬於整個專案，不因目前開啟的檔案而改變。
6. 第一次需要授權前，Agent 先說明預期權限類型、用途與可以同意的理由，並預告自建教學範例可能出現「這個應用程式未經 Google 驗證」。若畫面上的專案名稱與目前教材相符，使用者選擇「進階」，再選擇「前往『<教材名稱>』（不安全）」繼續授權；若只想離開則可選「返回安全的位置」。專案名稱不符、權限不符或沒有預期的繼續選項時立即停止並回報。
7. 完成一個代表真實使用方式的 UI 流程。
8. 若該流程使用 Apps Script 函式，查看編輯器下方的「執行記錄」；背景流程改看「執行項目」。
9. 回到對應的 Sheets、Forms、Drive、Docs、Gmail 或 Web App 查看可見結果。

Agent 預設只用文字指出操作位置，不操作使用者的 UI。只有使用者明確要求時才可協助開啟頁面；不得代替使用者完成授權、具外部影響的確認或最終成果判讀。OAuth、CAPTCHA、兩步驟驗證及權限同意也必須由使用者完成。

案例已有 Sheets 自訂選單、按鈕或其他日常入口時，學生的正常使用驗收必須走該入口，不能用 Apps Script 測試函式取代。測試函式只供 Agent 驗證或除錯，也不得在日常入口第一次建立成果前搶先建立永久表單、文件或其他資源。教師隨機測驗案例的固定順序是：`checkQuizBank` 通過 → Sheets 的 `測驗工具`建立第一份測驗 → 設定並檢查 `QUIZ_FORM_ID` → 學生預覽與作答；`testQuizNormal` 由 Agent 執行。

執行正常時只要求使用者回覆簡短結果。執行失敗時，請使用者直接複製「執行記錄」底下的文字訊息，不要求截圖或先自行解釋；只有無法用文字呈現的介面問題才改用截圖。

### F. Log 判讀

每個主要入口至少有：

- `[開始]`：正在處理什麼。
- `[設定]`：必要屬性是否齊全。
- `[成功]`：實際完成數量或結果。
- `[失敗]`：失敗步驟、中文原因及下一個檢查動作。

依需要加入 `[進度]`、`[略過]` 與 `[警告]`。Log 不得出現 Script Properties 實際值、完整 Webhook 內容、完整郵件本文或不必要的個資。

### G. 驗收與檢查點

每課至少完成：

1. Agent 完成正常測試。
2. Agent 完成錯誤測試，並證明錯誤發生後沒有繼續寫入。
3. Agent 完成重複執行測試，並證明沒有重複業務結果。
4. Script Properties 檢查。
5. 可見結果。
6. 繁體中文執行記錄。
7. 使用者親自完成本課指定的真實 UI 操作。
8. 一題與本課核心概念有關的收尾小問題；優先讓使用者只回覆選項數字。

第 4 課由 Agent 另測零筆、一筆與多筆。第 7 課由 Agent 完成模擬測試，學生驗收一次真實觸發。第 8 課由 Agent 完成本機測試；取得實際請求確認後，由 Agent 對部署網址測試正常、錯誤及重送請求，學生查看 GET、試算表與「執行項目」結果。

真實寄信、觸發器或部署需要學生帳號授權時，學生只執行一次真正的使用流程；這次結果補足遠端整合證據，正常／錯誤／重複等測試矩陣仍由 Agent 負責。

教學若暫時使用每分鐘等高頻觸發器，不能只用文字提醒學生稍後關閉。教材必須同時具備：

- 由學生親自在真正的 Sheets 選單或 Apps Script UI 啟用。
- 啟用後立刻在同一則教學指示引導學生產生測試事件、等待並查看結果；「已啟用」不是需要停下回報的檢查點。
- 顯示目前是否啟用與安全期限。
- 提供清楚的停止入口，並在驗收後立即引導學生關閉。
- 設定短暫的程式自動到期保護，學生忘記操作時也不會無期限耗用配額。
- 說明高頻設定只為縮短教學等待；正式使用需依需求改用較長間隔。
- 驗收與清理後核對[Google Apps Script 官方配額](https://developers.google.com/apps-script/guides/services/quotas)，說明觸發器每日總執行時間按建立者帳號跨專案加總，不是每個專案各有一份額度。
- 列出正式使用可選的時間間隔與每日執行次數，用該函式的實際平均執行時間及同帳號其他自動化共同估算；不得把理論上限直接當成安全值。

學生回答收尾小問題後，Agent 必須公布正確答案並用白話說明它和本課操作的關係。這不是考試，不論答對或答錯都算完成檢查點並可繼續下一課；不得要求重答或因答錯阻擋進度。

完成後，Agent 使用 `scripts/update_course_progress.py --phase 2` 將本課更新為 `completed`，通過檢查後建立只記錄本課驗收狀態的學生專案本機 commit。

若目前是使用者明確授權的 Learn-GAS 維護流程，還要把當課結束時完整累積的 `.claspignore` 與 `src/` 收錄到 `templates/activity-registration/lesson-XX`，在 `templates/catalog.json` 記錄來源 commit、檔案清單並將狀態改成 `validated`，通過 `scripts/validate_skills.py` 後再建立 Learn-GAS 本機 commit。一般學生專案不得反向修改技能包。

## 共用資料欄位

工作表會隨課程逐步擴充，最終使用以下欄位：

| 欄位 | 用途 | 首次使用 |
|---|---|---|
| 報名編號 | 每筆報名的穩定識別碼 | 第 3 課 |
| 提交時間 | 表單或 Webhook 收到資料的時間 | 第 3 課 |
| 姓名 | 假報名者姓名 | 第 1 課 |
| Email | `example.com` 假信箱或使用者自己的測試信箱 | 第 1 課 |
| 活動場次 | 上午場／下午場 | 第 1 課 |
| 驗證狀態 | 有效／無效及原因 | 第 3 課 |
| 處理狀態 | 待處理／文件已建立／寄送中／郵件已寄出 | 第 1 課 |
| 文件 ID | 避免重複建立文件 | 第 5 課 |
| 郵件 ID | 記錄 Gmail 已寄出郵件 | 第 6 課 |
| 寄送時間 | 記錄測試郵件實際寄送時間 | 第 6 課 |
| 資料來源 | 表單／Webhook | 第 3、8 課 |
| 請求 ID | Webhook 重送去重 | 第 8 課 |
| 最後更新時間 | 追蹤最近一次處理 | 第 4 課 |

欄位調整必須由欄位升級函式安全完成，不得清空使用者已完成的前課資料。

## Script Properties 演進

| 屬性 | 首次使用 | 用途 | 是否敏感 |
|---|---|---|---|
| `SPREADSHEET_ID` | 第 2 課 | 指定練習試算表 | 否，但不公開 |
| `FORM_ID` | 第 3 課 | 指定活動報名表單 | 否，但不公開 |
| `DOC_TEMPLATE_ID` | 第 5 課 | 指定文件範本 | 否，但不公開 |
| `OUTPUT_FOLDER_ID` | 第 5 課 | 指定測試輸出資料夾 | 否，但不公開 |
| `TEST_EMAIL` | 第 6 課 | 指定使用者自己的測試收件地址 | 個人資料 |
| `PROCESSING_BATCH_SIZE` | 第 7 課 | 限制一次處理筆數 | 否 |
| `WEBHOOK_TOKEN` | 第 8 課 | 驗證測試 Webhook | 是 |
| `WEB_APP_URL` | 第 8 課 | 指定實際部署的 `/exec` 測試網址 | 否，但不寫入程式、Log 或 Git |

屬性名稱可以進入 Git；實際值不得進入原始碼、測試、Log 或 Git。一般 Google 資源 URL／ID 等非敏感設定，若資源由 Agent 建立，Agent 必須在重新核對後直接於目前的私人教學對話提供可點擊網址、ID 所在的網址區段、可複製的完整 ID，以及逐欄填寫「指令碼屬性」的步驟；不得要求學生自己找網址或貼回來。若是使用者原有的資源，才由使用者主動提供 URL 給 Agent 協助擷取與整理。API Key、Token、密碼及其他敏感值不得貼進對話；Google 帳號密碼、OAuth access token 與 refresh token 永遠不得存入 Script Properties。

## 逐課教案

Agent 依目前課次只讀取一份：

1. [第 1 課：Google Sheets 基礎讀寫](lessons/lesson-01-sheets.md)
2. [第 2 課：Script Properties 與設定檢查](lessons/lesson-02-properties.md)
3. [第 3 課：Google Forms 與資料驗證](lessons/lesson-03-forms.md)
4. [第 4 課：Google Sheets 批次處理](lessons/lesson-04-batch.md)
5. [第 5 課：Google Docs／Drive 產生文件](lessons/lesson-05-docs-drive.md)
6. [第 6 課：Gmail 寄送測試郵件](lessons/lesson-06-gmail.md)
7. [第 7 課：表單觸發器與時間觸發器](lessons/lesson-07-triggers.md)
8. [第 8 課：Web App／Webhook](lessons/lesson-08-webapp-webhook.md)

## 課程中斷與恢復

使用者日後回來時，Agent 不要求重做整套課程。先讀取統一進度中的目前選擇；學員可以維持或切換階段。接著檢查所選階段的狀態、Git、`clasp status` 與上一個項目的遠端結果，再從該階段最早未通過的檢查點恢復。

如果使用者要改成自己的實際專案，保留本協定的 Agent-first、Git、Script Properties、測試、中文 Log、除錯與遠端確認規則；只替換案例資料與驗收結果。

## 官方依據

- [Properties Service](https://developers.google.com/apps-script/guides/properties)
- [Logging](https://developers.google.com/apps-script/guides/logging)
- [Installable Triggers](https://developers.google.com/apps-script/guides/triggers/installable)
- [Web Apps](https://developers.google.com/apps-script/guides/web)
