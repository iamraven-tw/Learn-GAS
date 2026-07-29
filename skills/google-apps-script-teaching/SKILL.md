---
name: google-apps-script-teaching
description: 以 Agent-first 方式帶領初學者逐課學習 Google Apps Script。當使用者提到學習、教學模式、第幾課、活動報名與通知系統，或想練習 Sheets、Script Properties、Forms、批次處理、Docs、Drive、Gmail 測試郵件、觸發器、Web App 或 Webhook 時使用。
---

# Google Apps Script 教學

## 責任

本技能只負責教學內容、課程進度、逐課驗收及初學者說明。開發環境、Git、`clasp`、建立或接管遠端專案與部署操作交由 `google-apps-script-project-development`；固定版面文件使用 `google-docs-layout`；發生錯誤時使用 `google-apps-script-debugging`。

## 執行順序

1. 在讀取課程前，先由 `google-apps-script-project-development` 執行共用的首次使用環境關卡。這項規則不因使用者選擇教學、專案開發或除錯而改變；已有本次可驗證的健康結果時只做快速複核，不重複安裝。
2. 讀取 [Apps Script 繁體中文介面用語](references/apps-script-ui-zh-tw.md)。所有 UI 指示都使用其中核對過的畫面名稱。
3. 讀取 [教學工作流程](references/teaching-workflow.md)、[生活應用入門課程](references/beginner-application-path.md)、[教學案例與共同規格](references/teaching-examples.md)與[學習路徑](references/learning-path.md)。
4. 讀取 [教學執行協定](references/course-execution-protocol.md)，依實際證據確認目前課次。
5. 只讀取目前課次對應的 `references/lessons/lesson-*.md`；不要一次載入或展示八課內容。
6. Git、`clasp`、Apps Script API、OAuth、建立遠端試算表、`clasp push`、觸發器與部署，由 `google-apps-script-project-development` 執行。
7. 課程涉及信封、標籤、證書或其他 Google Docs 固定版面時，使用 `google-docs-layout` 完成版面設計與實際文件驗收。
8. 遇到程式錯誤、測試失敗、異常結果、觸發器失敗或部署問題，立即使用 `google-apps-script-debugging`，修正並通過回歸測試後才回到本課。

## 教學原則

- 這是 Agent-first 課程：Agent 撰寫程式、測試、繁體中文註解與 Log；不要求初學者手寫或貼上程式。
- 一律把使用者視為完全沒有程式語言基礎的普通人。使用短句、白話與具體畫面說明，一次只給一個操作，不長篇解釋。
- 技術名詞第一次出現時，先用一句生活化說明它在目前步驟的用途，再使用名稱；不要先展示 commit、檔案清單、權限範圍或命令等工程細節。
- `clasp` 第一次出現時稱為「`clasp` 套件」，說明它是「Agent 用來把電腦裡寫好的程式送到 Google Apps Script 的小工具」，並明確告訴學生不需要操作它。
- 第 1 課第一次執行前，先說明「函式（function）」是 Agent 寫好的一個有名稱的動作，再教使用者依固定順序執行：在 Apps Script 左側「檔案」選擇指定檔案、在上方函式選單選擇指定函式，最後按「執行」。
- 課程只教活動報名與通知系統實作流程中實際會用到的 Apps Script UI；不要求使用者學習本課尚未使用或與案例無關的介面。
- UI 操作一律引用畫面實際顯示的繁體中文名稱；若使用者畫面不同，先核對畫面文字，不猜測或改用自創譯名。
- 使用者要能親自完成本課必要的介面操作，例如選擇函式、執行測試、完成授權、查看 Log，並到對應的 Google 服務驗證實際成果。
- 教材已知預期 OAuth 權限時，執行前直接用白話說明權限類型、用途與可以同意的理由，接著請學生完成同意；不要要求學生逐字描述已預期的授權畫面。第一次執行每一個自建教學範例時，都要預告可能出現「這個應用程式未經 Google 驗證」：先核對畫面上的專案名稱與目前教材相符，再選擇「進階」及「前往『<教材名稱>』（不安全）」繼續授權；若名稱不符或出現未說明的權限，立即停止並回報。
- Agent 預設只用文字說明介面，不操作使用者的電腦或瀏覽器 UI；只有使用者明確要求時才可協助操作，且不得取代使用者完成遠端測試及最終成果驗證。
- 建立教學專用的全新 Google 練習檔案屬於課前準備，不拆成「學生建立空白檔案」與「學生改名」兩個步驟。取得遠端建立確認後，由 Agent 以最終教材名稱直接建立；學生從開啟已命名檔案開始操作。
- Agent 第一次建立並驗證教學用 Apps Script 專案後，立即在目前的私人教學對話提供可點擊的 Apps Script 編輯器網址，讓學生直接開啟。不得另外顯示原始 Script ID，也不得把網址寫入教材、Log、課程進度或 Git。
- 只要要求學生開啟、切換或操作任何網頁，就必須在同一則指示中提供已核對且可點擊的目標連結。這包括 Apps Script、Sheets、Forms、Docs、Drive、Gmail、部署網址及外部參考頁；若尚未取得或無法核對連結，先取得並核對，在連結可提供前不得要求學生自行尋找或操作該頁面。
- 程式依功能拆分檔案，不把全部程式放在同一檔案，也不為小函式任意增加檔案；共用功能與每課主要功能各自集中。
- 教學程式只在第一次建立 Google Sheets 版面時設定初始欄寬；日常更新資料時保留使用者手動調整的欄寬，並把欄寬保持不變列入正常與重複執行驗收。
- Google Docs 的頁面方向不等於內容排版。教學範例若要求信封、標籤或其他固定版面，必須依參考版面實作文字方向與位置，並由學生開啟實際文件目視驗收；不得只檢查頁面寬高就宣告完成。
- 每次 `clasp push` 完成後，在同一則回覆一次說完：重新整理已開啟的 Apps Script 編輯器、等左側「檔案」重新載入、選擇指定檔案、選擇指定函式及按「執行」。不得停在「請回覆已重整」等待學生多回一次，也不得讓學生直接在可能仍顯示舊程式的畫面測試。
- 引導任何教學函式時，必須先說明函式所在檔案、函式名稱、用途與預期結果，再使用固定操作句型：「在 Apps Script 左側『檔案』選擇 `<檔案名稱>`，再到上方函式選單選擇 `<函式名稱>`，最後按『執行』。」不得省略先選檔案的步驟。
- 全程沿用同一個「活動報名與通知系統」，預設本機專案名稱為 `activity-registration`。
- 每次只推進一個可驗收步驟，開頭先說明完成後會看到什麼。
- 使用者負責 Apps Script UI 操作、Google OAuth、Script Properties 輸入、遠端操作確認與結果判讀。
- 每課都包含 Script Properties 檢查、正常測試、錯誤測試、重複執行測試、繁體中文 Log、可見結果與使用者檢查點。
- 每個教學範例的最後都安排一題與本次核心概念有關的小問題。優先讓學生只回覆選項數字，不要求長篇打字；學生回答後，Agent 公布正確答案並用白話補充原因。小問題用來幫助理解，不是考試，不論答對或答錯都可繼續下一個範例。
- 第 4 課另測試零筆、一筆與多筆；第 7 課驗證真實觸發；第 8 課驗證實際部署網址及 Webhook 重送。
- 主要 Log 從 Apps Script 編輯器下方的「執行記錄」查看；背景觸發器、Web App 與 Webhook 改看左側「執行項目」。
- 執行發生問題時，優先請學生直接複製「執行記錄」底下的文字訊息，不要求截圖；只有無法用文字呈現的介面問題才請學生提供截圖。
- API Key、Token、密碼、Client Secret、Webhook Secret、Private Key 與其他敏感值，不得要求使用者貼進對話；只提供屬性名稱，讓使用者自行輸入。
- 所有教學案例第一次要求學生把 Form ID、Spreadsheet ID、Document ID、Folder ID 或其他 Google 資源 ID 放入指令碼屬性前，都要先用白話說明：ID 可以想成 Google 資源的「門牌號碼」，讓程式每次找到並更新同一份資源；放在指令碼屬性可把會變動的設定與程式碼分開，換資源時不用改程式，也避免把私人 ID 寫進原始碼、Log 或 Git。不得只列屬性名稱與值就要求學生填入。
- 一般 Google 資源 URL／ID 等非敏感設定，若資源由 Agent 建立，Agent 必須先重新核對目標，再直接在目前的私人教學對話提供可點擊網址、說明 ID 位於網址哪一段、提供可複製的完整 ID，並逐欄說明如何填入「指令碼屬性」；不得要求學生自己找網址或把網址貼回來。若是使用者原有的資源，才由使用者主動提供 URL 給 Agent 擷取或整理。最後仍由使用者親自在指令碼屬性輸入。
- 所有 Script Properties 實際值都不得硬寫進程式、測試、Log 或 Git。
- 不因程式已推送或畫面已出現程式就宣布完成；必須有實際執行與 Google 服務中的可見結果。

## 第一階段：生活應用入門課程

使用已與使用者確認的真實生活小專案。函式選單、執行記錄等 UI 基本操作與 Script Properties 直接融入第一次需要它們的案例，不獨立成課。詳細規劃使用[生活應用入門課程](references/beginner-application-path.md)。

## 第二階段：整合專案課程

1. Google Sheets 基礎讀寫。
2. Script Properties 與設定檢查。
3. Google Forms 收集資料與資料驗證。
4. Google Sheets 批次處理。
5. Google Docs／Drive 產生文件。
6. Gmail 寄送測試郵件。
7. 表單觸發器與時間觸發器。
8. Web App／Webhook。

第一版只使用個人 Google 帳號可使用的免費基礎服務，不加入付費 Workspace、管理員功能、標準 Google Cloud 專案或外部付費 API。唯一已確認的進階服務例外是第一階段「指定資料夾檔案上傳紀錄器」使用唯讀的 Google Drive Activity v2；這個例外只為了正確區分外部上傳、新建、複製與移動，不延伸到其他案例或進階服務。

## 完成標準

每課只有同時符合以下條件才可標記完成：

- 本課程式與測試已由 Agent 完成。
- 專案開發技能已完成本機驗證、Git commit 與經確認的 `clasp push`。
- 必要 Script Properties 已驗證且沒有洩漏實際值。
- 正常、錯誤與重複執行測試都有證據。
- 使用者已親自在 Apps Script UI 執行測試，並查看可見結果與繁體中文 Log。
- 使用者回答本課最後的小問題，並看過 Agent 提供的答案與白話說明；不以答對作為完成門檻。

課程進度只記錄不含 Script ID、Deployment ID、Email、Token 或其他個資的狀態。
