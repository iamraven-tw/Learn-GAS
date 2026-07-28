# Google Apps Script Project Guide

這是一個準備公開到 GitHub 的 Agent Skill 專案，用來逐步教導使用者學習 Google Apps Script，並引導規劃、建立、驗證與維護實際專案。

## 專案目標

- 先釐清 Apps Script 類型、資料來源、觸發方式與部署形式。
- 以可見成果、權限說明、驗證與檢查點組成逐課教學。
- 以 AI Agent 代寫程式與操作本機工具，初學者不必親自手寫。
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
└── skills/
    └── google-apps-script-project-guide/
        ├── SKILL.md
        ├── agents/
        │   └── openai.yaml
        ├── examples/
        │   ├── activity-registration-course/
        │   ├── basic-project/
        │   └── first-sheet-lesson/
        ├── references/
        │   ├── basic-application-routing.md
        │   ├── clasp-workflow.md
        │   ├── course-execution-protocol.md
        │   ├── development-environment.md
        │   ├── debugging-workflow.md
        │   ├── lessons/
        │   ├── learning-path.md
        │   ├── project-workflow.md
        │   ├── teaching-examples.md
        │   ├── teaching-workflow.md
        │   └── security-and-github.md
        └── scripts/
            └── validate_skill.py
```

## 驗證

```bash
python3 skills/google-apps-script-project-guide/scripts/validate_skill.py
```

## 使用技能

目前可直接讀取：

```text
skills/google-apps-script-project-guide/SKILL.md
```

正式發布前，仍需要決定授權條款、補齊實際使用測試，並檢查公開內容中沒有帳號、Script ID、OAuth 憑證或其他私人資訊。

## 預設教學起點

當使用者沒有指定程度或專案時，先使用：

```text
skills/google-apps-script-project-guide/references/development-environment.md
```

由 Agent 完成系統健檢；既有環境完整就跳過安裝，缺少時才準備專案內 `clasp`。確認 Apps Script API 與 OAuth 後，依免費基礎應用分流選擇建立、接管、遷移盤點或教學模式。

## 主要參考資料

- [Google Apps Script：使用 clasp](https://developers.google.com/apps-script/guides/clasp)
- [Google Apps Script：專案資訊清單](https://developers.google.com/apps-script/manifest)
- [google/clasp](https://github.com/google/clasp)
