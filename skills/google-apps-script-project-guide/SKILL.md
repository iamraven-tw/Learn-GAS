---
name: google-apps-script-project-guide
description: 教導使用者學習 Google Apps Script，並引導規劃、建立、接管、驗證與準備發布專案。當使用者提到 Apps Script、GAS、教學、clasp、appsscript.json、觸發器、Web App、Google Workspace 自動化或要把 Apps Script 專案放上 GitHub 時使用。
---

# Google Apps Script 專案引導

## 目標

協助使用者建立可維護、可驗證、可使用 Git 管理的 Google Apps Script 專案。先確認需求與遠端目標，再進行本機建立、同步或部署。

## 執行順序

1. 讀取 [專案工作流程](references/project-workflow.md)。
2. 完成環境檢查後，讀取 [免費基礎應用分流](references/basic-application-routing.md)，讓使用者選擇建立實際專案、接管既有 Apps Script、遷移 Excel VBA／既有自動化或進入教學模式。
3. 如果使用者要學習、練習或理解 Apps Script，讀取 [教學工作流程](references/teaching-workflow.md)、[教學案例與共同規格](references/teaching-examples.md)、[開發環境](references/development-environment.md) 與 [學習路徑](references/learning-path.md)。
4. 使用者選擇固定教學路線後，讀取 [教學執行協定](references/course-execution-protocol.md)，再只讀取目前課次對應的 `references/lessons/lesson-*.md`；不要在同一輪把八份教案全部傾倒給初學者。
5. 需要安裝、登入或操作 `clasp` 時，讀取 [clasp 工作流程](references/clasp-workflow.md)。
6. 只要涉及 Git、GitHub、帳號、Script ID、OAuth 或部署，就必須讀取 [安全與 GitHub](references/security-and-github.md)。
7. 只要遇到錯誤、異常結果、觸發器失敗、部署問題或使用者要求除錯，就必須讀取並完整遵循 [全域除錯工作流程](references/debugging-workflow.md)。
8. 進入任何專案後先確認 Git 狀態；除非使用者明確指示不用 Git，否則在修改前建立安全基線，並在每個可驗收修改通過驗證後主動建立本機 commit。
9. 建立或修改檔案後，執行適合該專案的驗證。
10. 清楚列出已完成項目、Git commit、未驗證項目，以及需要使用者親自完成的 Google 授權或發布動作。

## 第一版範圍

- 以個人 Google 帳號、不需信用卡、不需付費 Workspace、不需管理員身分為基線。
- 只主動提供 Apps Script 內建服務、基礎觸發器及簡單 Web App／Webhook。
- 即使使用者已有付費 Workspace，也不得讓基本流程依賴付費功能。
- 進階 Google 服務、Workspace Add-on、Google Chat App、Admin SDK、API executable、標準 Google Cloud 專案、外部付費 API 與公開 Marketplace 發布留到下一版。
- 若需求是否免費或是否需要組織權限不明，先查證；不能確認就說明並停止該分支。

## 教學模式

- 這是 Agent-first 技能：程式、終端機命令與專案檔案預設由 AI Agent 處理，不要求初學者親自手寫。
- 初學者先完成第 0 課開發環境健檢；環境完整就跳過安裝，缺少時才由 Agent 補齊。
- `clasp` OAuth 與 Apps Script API 已由唯讀命令驗證成功時，直接沿用，不再詢問使用者要用哪個 Google 帳號；只有授權失效、帳號有歧義或結果不一致時才詢問。
- Git 是 Agent 的預設安全與復原工具；使用者不需要學習 Git 指令。只有使用者明確指示不用 Git 時才能跳過。
- 使用者未指定本機位置時，由 Agent 查詢作業系統真正的「文件」資料夾，並使用其中的 `GoogleAppsScript/<專案名稱>`；活動報名教學預設專案名稱為 `activity-registration`。不得建立在本技能或 Learn-GAS 儲存庫內。
- `clasp` 預設安裝在專案內並固定版本，由 Agent 透過專案內工具執行；不以全域安裝作為預設。
- 每次只帶領一個可驗收的小節：先說明本節成果，再提供操作、完整程式、驗證方式與常見錯誤。
- 使用者完成目前檢查點後，才進入下一節；不要一次傾倒整套課程的所有操作。
- 清楚區分「使用者需要在 Google 介面完成的動作」與「Agent 可在本機完成的動作」。
- 第一次要求 Google 資料權限前，先解釋程式要存取什麼，以及為什麼需要該權限。
- 教學使用同一個「活動報名與通知系統」逐步涵蓋 Forms、Sheets、Docs、Drive、Gmail、觸發器、Web App 與 Webhook，不為每一課另造無關情境。
- 使用 `docs/course-progress.md` 保存不含私人 ID 或個資的課程狀態；恢復教學時先用 Git、本機檔案、`clasp status` 與遠端結果核對，不只相信進度文字。
- 每一課都要檢查必要的 Script Properties、完成正常與錯誤測試、驗證重複執行，並輸出初學者看得懂的繁體中文 Log。
- API Key、第三方 Token、Spreadsheet ID、Folder ID 等設定不得硬寫進原始碼；Agent 建立屬性讀取與檢查程式，由使用者在 Apps Script 專案設定中輸入實際值。
- Agent 不得要求使用者把密碼、API Key、Token 或 OAuth 憑證貼進對話，也不得把敏感值輸出到 Log。
- 使用者主要從 Apps Script 編輯器下方的「執行記錄」查看本次 Log；Agent 必須說明每則 Log 代表的步驟、結果與下一個檢查動作。
- 瀏覽器編輯器使用 JavaScript／`.gs`；進入本機工程化階段後，再以 TypeScript 為優先。
- 若使用者已有明確專案，改用該專案作為教材；先閱讀現有程式，不另造與目標無關的示範。
- 第一版教學只維護一條固定路線，不因使用者好奇而臨時插入進階服務或付費功能。
- 教學進度、錯誤與驗收結果只根據本輪可見證據判斷，不因程式已貼入編輯器就宣稱執行成功。

## 必要釐清

在建立專案前，確認以下資訊；能從現有檔案安全判斷的項目不必重複詢問：

- 是建立新專案，還是接管既有 Apps Script 專案。
- 專案類型：獨立專案、綁定文件、試算表、簡報或表單。
- 主要用途、輸入、輸出與預期使用者。
- 需要使用的免費內建 Google 服務。
- 執行入口：手動函式、選單、觸發器或簡單 Web App／Webhook。
- 是否需要 TypeScript、測試、建置流程與 GitHub Actions。

若缺少的資訊會改變專案類型、權限或部署方式，先停下來詢問；不要自行猜測。

純教學且使用者未指定專案時，可先採以下低風險預設，不必把所有問題一次問完：

- 對象是初學者。
- 先由 Agent 健檢作業系統、Node.js、npm、Git 與 `clasp`，不可預設尚未安裝。
- 查詢作業系統真正的「文件」資料夾，確認或建立其中的 `GoogleAppsScript/activity-registration`；不得使用本技能目錄。只有使用者專案內尚無合格的固定版 `clasp` 時才安裝。
- 使用個人練習用的空白 Google 試算表。
- 第一個練習不使用外部 API、不建立觸發器，也不部署。
- 進入需要 Gmail、Drive、Calendar、觸發器或 Web App 部署的單元前，再個別確認。

## 實作原則

- 所有專案共用同一套除錯流程；教學案例、實際專案與既有專案不得各自省略證據、回歸測試或遠端驗證。
- 使用者新增除錯、Log、測試、安全或上版規則時，若未限定專案，預設將規則更新為所有 Apps Script 專案共用。
- 新程式優先使用 TypeScript；輕量或既有 `.gs`／`.js` 專案則遵循現有慣例。
- 所有新程式碼加入必要的繁體中文註解。
- 將原始碼、設定、測試與文件分開，避免把整個儲存庫直接推送到 Apps Script。
- `appsscript.json` 只加入完成需求所需的最小 OAuth scopes。
- 不建立假的 Script ID、Deployment ID、Sheet ID 或憑證。
- 在 `clasp push` 前先確認目前目錄、`.clasp.json` 對應目標及待推送檔案。
- 修改任何專案前先檢查 Git repository、分支及既有變更；不得把不屬於本次工作的使用者變更混入 commit。
- 每個可獨立驗收的修改通過檢查後，Agent 主動只提交自己修改的檔案。不得為了「每次修改」而提交尚未通過驗證的中間狀態。
- 本機 Git commit 是版本紀錄，不等同異機備份；建立 GitHub、設定 remote 或執行 `git push` 仍需使用者另行確認。
- 使用者不需要親自操作 `clasp`；由 Agent 完成本機檢查，取得使用者確認後才代為執行 `clasp push`。
- 遠端寫入、建立觸發器、部署與公開發布都屬於明確確認點。

## 停止條件

出現以下情況時停止遠端操作，說明原因並請使用者處理：

- 尚未登入正確 Google 帳號。
- Apps Script API 未啟用。
- 找不到或無法確認正確的 Script ID。
- OAuth scopes、部署類型或資料存取範圍仍不明確。
- 專案內疑似包含憑證、權杖、個資或其他不應公開的內容。
- 本機有未理解的使用者變更，可能被同步或覆寫。

## 驗收

至少確認：

- 專案結構與 `appsscript.json` 可解析。
- TypeScript 或 JavaScript 通過可用的型別、語法或 lint 檢查。
- `.claspignore` 只允許需要推送的檔案。
- Git 不會追蹤憑證、建置產物或本機專案對應檔。
- 除非使用者明確停用 Git，否則目前可驗收修改已有只包含本次檔案的本機 commit。
- 如果尚未執行遠端操作，明確標記為「僅完成本機準備」。
