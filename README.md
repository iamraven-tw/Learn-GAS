# Google Apps Script Agent Skills

這是一組準備公開到 GitHub 的 Agent Skills，將 Google Apps Script 工作拆成「教學」「專案開發」「除錯」與「Google Docs 固定版面」四個清楚責任。

## 專案目標

- `google-apps-script-teaching`：以可見成果、權限說明、測試與檢查點帶領固定課程。
- `google-apps-script-project-development`：處理環境、Git、`clasp`、建立、接管、同步與部署。
- `google-apps-script-debugging`：處理重現、紀錄檔(Log)、錯誤分類、最小修正與回歸測試。
- `google-docs-layout`：把信封、標籤、證書等參考版面轉成 Apps Script 排版、程式驗證與實際文件目視驗收。
- 四個技能共同採 Agent-first；使用者不必親自手寫程式或操作終端機。
- 使用者未指定目的時，整組技能先詢問要「做 Apps Script 專案」或「學習 Apps Script」；做專案再選建立或接管，選教學則讓學員在開始前自由選擇第一階段或第二階段，兩者沒有先修限制。第一階段五個案例彼此獨立，可自由選擇；第二階段八課共用同一個累積專案，開始後固定依序完成第 1 至第 8 課。
- 模式與專案／案例選定後，再由 Agent 觸發共用開發環境關卡；完整就沿用，缺少時才補齊。
- 共用關卡先檢查電腦層的 Node.js、npm、Git、文件資料夾、Apps Script API 與 OAuth；目標專案確定後，再完成該專案的目錄、忽略規則、Git 與專案內 `clasp`。
- 使用者未指定位置時，由 Agent 查詢 macOS／Windows 真正的「文件」資料夾，並使用其中的 `GoogleAppsScript/<專案名稱>`；活動報名教學預設為 `activity-registration`，不得建立在本技能儲存庫內。
- 第一版以個人 Google 帳號可免費使用的 Apps Script 內建服務為範圍，不要求信用卡、付費 Workspace 或管理員身分。
- 共用流程先完成目的與課程／專案選擇，再做電腦層唯讀健檢及專案層環境建置。
- 第一階段使用五個彼此獨立、可自由選擇的單一主要 App 生活案例；第二階段則以同一個活動報名與通知系統逐課累積 Forms、Sheets、Docs、Drive、Gmail、觸發器、Web App 與 Webhook，因此不能跳課。
- 第一階段五個案例的完整已驗收 `.gs` 程式已收錄在 `skills/google-apps-script-teaching/templates/beginner/`；新學生專案直接取用模板，不重新生成案例程式。
- 第二階段每課完成使用者驗收後，將當時完整累積程式沉澱為 `templates/activity-registration/lesson-XX`；`pending` 草稿不得發放給一般學習者。
- 學員第一次選擇任一階段時會在獨立課程工作區自動建立涵蓋兩階段的進度檔；第一階段分別記錄五個獨立案例，讓學員自由挑選未完成案例；第二階段開始後鎖定到第 8 課完成，中斷時由 Agent 從最早未完成處恢復，不要求學生手動維護。
- 每課都由 Agent 管理程式與 `clasp`，並包含 Script Properties、測試、防止重複執行及繁體中文紀錄檔(Log)。
- 實際專案與教學使用同一套品質標準：Script Properties 檢查、正常／錯誤／重複執行測試、可見成果、繁體中文紀錄檔(Log)與使用者驗收都是強制門檻。
- Apps Script 更新 Google Sheets 時預設保留使用者手動調整的欄寬；只有第一次建立版面或需求明確要求固定版面時才設定欄寬。
- 建立與接管使用不同流程；接管先唯讀盤點並保護既有狀態。
- 需要安裝型觸發器時，Agent 可建立防止重複的設定與檢查函式；說明影響後由使用者親自執行並在「觸發條件」與「執行項目」驗證。
- Agent 預設不操作使用者的電腦或瀏覽器 UI；以已核對的繁體中文介面名稱，一次提供一個操作步驟與成功判斷。只有使用者明確要求時，才協助操作當次指定的 UI。
- 只要要求使用者開啟、切換或操作任何網頁，Agent 必須在同一則指示中提供已核對且可點擊的目標連結；尚未取得連結時，先取得並核對，不要求使用者自行尋找頁面。
- 教學模式的正常、錯誤、重複執行及課程特有工程測試由 Agent 完成；使用者只做必要設定、授權、真正的 UI 使用流程與可見成果判斷。實際專案則依風險與可用執行管道安排遠端驗證。
- Git 預設列入開發環境；除非使用者明確停用，Agent 會在每個可驗收修改通過測試後主動建立本機 commit。
- 所有教學與實際專案共用全域除錯流程：重現、蒐集紀錄檔(Log)、分類、最小修正、回歸測試、Git 上版及遠端驗證。
- 協助建立全新專案，或安全接管既有專案。
- 使用 `clasp` 管理本機與 Apps Script 遠端專案。
- 對使用者第一次提到 `clasp push` 時，先說明它是把本機已完成並通過測試的程式與資訊清單同步到指定 Google Apps Script 專案，而且不等於執行程式、寄信、建立觸發器或部署；說明後給出並持續使用中文名稱「推送到Apps Script(clasp push)」。
- 所有面向一般使用者或初學者的技術術語，都先用白話解釋用途，再寫成「中文名稱(English)」；例如固定使用「紀錄檔(Log)」，不得只使用英文術語。完整規則與常用名稱見[初學者術語規則](skills/learner-facing-terminology.md)。
- 預設採最小 OAuth 權限，避免憑證與專案識別資訊進入版本控制。
- 在任何遠端寫入、部署或 GitHub 發布前，要求使用者確認。

## 專案結構

```text
.
├── README.md
├── AGENTS.md
├── .gitignore
├── scripts/
│   └── validate_skills.py
└── skills/
    ├── learner-facing-terminology.md
    ├── google-apps-script-teaching/
    │   ├── SKILL.md
    │   ├── agents/
    │   ├── examples/
    │   ├── scripts/
    │   ├── templates/
    │   └── references/
    │       └── lessons/
    ├── google-apps-script-project-development/
    │   ├── SKILL.md
    │   ├── agents/
    │   ├── examples/
    │   └── references/
    ├── google-apps-script-debugging/
    │   ├── SKILL.md
    │   ├── agents/
    │   └── references/
    └── google-docs-layout/
        ├── SKILL.md
        ├── agents/
        └── references/
```

## 驗證

```bash
python3 scripts/validate_skills.py
```

## 使用技能

依需求使用其中一個入口：

```text
skills/google-apps-script-teaching/SKILL.md
skills/google-apps-script-project-development/SKILL.md
skills/google-apps-script-debugging/SKILL.md
skills/google-docs-layout/SKILL.md
```

如果使用者只說要使用這組 Google Apps Script 技能、尚未指定目的，使用 `google-apps-script-project-development` 作為共同分流入口，先詢問要做專案或學習。

`google-docs-layout` 不是新的首頁模式；選定的教學案例或實際專案涉及信封、標籤、證書、名牌、票券或其他 Google Docs 固定版面時，再由教學、專案開發或除錯技能轉入。

正式發布前，仍需要決定授權條款、完成第二階段逐課模板與實際使用驗收、檢查題庫及範例資料的公開使用條件，並確認公開內容中沒有帳號、Script ID、OAuth 憑證或其他私人資訊。

## 預設教學起點

使用者要學習時，先使用：

```text
skills/google-apps-script-teaching/SKILL.md
```

使用者已明確選擇教學階段時，先建立或讀取統一課程進度，再轉交專案開發技能完成共用環境關卡；既有環境完整就跳過安裝，缺少時才補齊。使用者只說想學習時，只先詢問要第一階段或第二階段；兩者沒有先修限制。第一階段五個案例各自獨立，由學員自由選擇；第二階段八課共用同一個累積專案，不再詢問階段或下一課，依序自動前進。發生錯誤時轉用除錯技能。

## 主要參考資料

- [Google Apps Script：使用 clasp](https://developers.google.com/apps-script/guides/clasp)
- [Google Apps Script：專案資訊清單](https://developers.google.com/apps-script/manifest)
- [google/clasp](https://github.com/google/clasp)
