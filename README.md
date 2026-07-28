# Google Apps Script Agent Skills

這是一組準備公開到 GitHub 的 Agent Skills，將 Google Apps Script 工作拆成「教學」「專案開發」「除錯」三個清楚責任。

## 專案目標

- `google-apps-script-teaching`：以可見成果、權限說明、測試與檢查點帶領固定課程。
- `google-apps-script-project-development`：處理環境、Git、`clasp`、建立、接管、同步與部署。
- `google-apps-script-debugging`：處理重現、Log、錯誤分類、最小修正與回歸測試。
- 三個技能共同採 Agent-first；使用者不必親自手寫程式或操作終端機。
- 初學者先由 Agent 唯讀檢查既有環境；完整就沿用，缺少時才補齊 Node.js 與專案內 `clasp`，再進入免費基礎應用分流。
- 使用者未指定位置時，由 Agent 查詢 macOS／Windows 真正的「文件」資料夾，並使用其中的 `GoogleAppsScript/<專案名稱>`；活動報名教學預設為 `activity-registration`，不得建立在本技能儲存庫內。
- 第一版以個人 Google 帳號可免費使用的 Apps Script 內建服務為範圍，不要求信用卡、付費 Workspace 或管理員身分。
- 環境完成後，分流為建立實際專案、接管既有 Apps Script、遷移 Excel VBA／既有自動化或固定路線教學。
- 教學以同一個活動報名與通知系統逐步操作 Forms、Sheets、Docs、Drive、Gmail、觸發器、Web App 與 Webhook。
- 每課都由 Agent 管理程式與 `clasp`，並包含 Script Properties、測試、防止重複執行及繁體中文 Log。
- Git 預設列入開發環境；除非使用者明確停用，Agent 會在每個可驗收修改通過測試後主動建立本機 commit。
- 所有教學與實際專案共用全域除錯流程：重現、蒐集 Log、分類、最小修正、回歸測試、Git 上版及遠端驗證。
- 協助建立全新專案，或安全接管既有專案。
- 使用 `clasp` 管理本機與 Apps Script 遠端專案。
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
    ├── google-apps-script-teaching/
    │   ├── SKILL.md
    │   ├── agents/
    │   ├── examples/
    │   └── references/
    │       └── lessons/
    ├── google-apps-script-project-development/
    │   ├── SKILL.md
    │   ├── agents/
    │   ├── examples/
    │   └── references/
    └── google-apps-script-debugging/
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
```

正式發布前，仍需要決定授權條款、補齊實際使用測試，並檢查公開內容中沒有帳號、Script ID、OAuth 憑證或其他私人資訊。

## 預設教學起點

使用者要學習時，先使用：

```text
skills/google-apps-script-teaching/SKILL.md
```

教學技能會先轉交專案開發技能完成第 0 課環境健檢；既有環境完整就跳過安裝，缺少時才補齊。進入課程後沿用同一個「活動報名與通知系統」，發生錯誤時轉用除錯技能。

## 主要參考資料

- [Google Apps Script：使用 clasp](https://developers.google.com/apps-script/guides/clasp)
- [Google Apps Script：專案資訊清單](https://developers.google.com/apps-script/manifest)
- [google/clasp](https://github.com/google/clasp)
