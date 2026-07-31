# Learn-GAS 安裝規格

本文件是 Learn-GAS 技能包的唯一安裝規格，供一般使用者與 AI Agent 共同核對。`README.md` 只提供專案介紹與快速開始；遇到安裝、更新、檢查或移除問題時，一律以本文件為準。

## 安裝原則

- 複製或下載本儲存庫不等於完成技能安裝。
- `skills/` 是技能包原始內容，不是 Agent 自動掃描的通用安裝目錄。
- Learn-GAS 會在本儲存庫外建立學員的 Apps Script 專案，因此預設採使用者層級的全域安裝。
- Agent 必須依目前實際使用的用戶端選擇路徑，不得依模型名稱判斷。例如在 Antigravity 中使用 Claude 模型，仍應使用 Antigravity 的安裝路徑。
- 一次只安裝到目前用戶端對應的一個位置，不得同時寫入三套全域技能目錄。
- 一般使用者不需要親自輸入終端機命令。取得安裝要求後，由 Agent 負責檢查、複製與驗證；遇到帳號登入、系統權限或既有檔案衝突時，再請使用者處理必要步驟。

## 支援的用戶端與安裝位置

### 使用者層級的全域安裝

| 用戶端 | 技能根目錄 | 適用範圍 |
|---|---|---|
| Anthropic Claude Code | `~/.claude/skills/` | 使用者的所有本機 Claude Code 專案 |
| OpenAI Codex | `~/.agents/skills/` | 使用者的所有本機 Codex 專案 |
| Google Antigravity | `~/.gemini/config/skills/` | 使用者的所有 Antigravity 工作區 |

`~` 代表目前 Agent 用戶端實際使用的家目錄。Agent 必須從執行環境解析完整路徑，不得硬寫特定使用者名稱。在 Windows、Windows Subsystem for Linux(WSL)或其他隔離環境中，應使用該用戶端實際讀取的家目錄，不得以檔案總管顯示的資料夾名稱猜測。

若使用的是獨立 Antigravity CLI，而不是 Antigravity 桌面版或 IDE，先核對該版本的官方文件與實際技能清單；Antigravity CLI 可能使用 `~/.gemini/antigravity-cli/skills/`，不得與 Antigravity 桌面版路徑混用。

### 專案限定安裝

只有使用者明確要求技能只在單一專案使用時，才採用以下位置：

| 用戶端 | 專案技能根目錄 |
|---|---|
| Anthropic Claude Code | `<專案根目錄>/.claude/skills/` |
| OpenAI Codex | `<專案根目錄>/.agents/skills/` |
| Google Antigravity | `<工作區根目錄>/.agents/skills/` |

Learn-GAS 的一般學習與實際專案預設不採專案限定安裝，因為學員專案會建立在本技能儲存庫外。

## 必須安裝的內容

安裝來源固定為本儲存庫的 `skills/`。Agent 必須安裝以下四個完整技能目錄：

```text
skills/
├── google-apps-script-project-development/
├── google-apps-script-teaching/
├── google-apps-script-debugging/
└── google-docs-layout/
```

同時必須把下列共用術語文件放在上述四個技能目錄的共同上一層：

```text
skills/learner-facing-terminology.md
```

安裝後的結構應如下，其中 `<技能根目錄>` 必須替換成目前用戶端的實際路徑：

```text
<技能根目錄>/
├── learner-facing-terminology.md
├── google-apps-script-project-development/
│   └── SKILL.md
├── google-apps-script-teaching/
│   └── SKILL.md
├── google-apps-script-debugging/
│   └── SKILL.md
└── google-docs-layout/
    └── SKILL.md
```

每個技能目錄內的 `agents/`、`examples/`、`references/`、`scripts/` 與 `templates/` 都屬於技能包內容。安裝時不得只複製 `SKILL.md`，也不得把四個技能合併成一個目錄。

`agents/openai.yaml` 是 OpenAI 介面的顯示名稱與預設提示資訊，不是安裝路徑設定。Claude Code 與 Antigravity 可以保留這些檔案，但不應把它們誤認為各自的啟動入口。

## Agent 安裝流程

1. 確認目前開啟的是本 Learn-GAS 儲存庫，並讀取 `README.md`、`AGENTS.md`、`CLAUDE.md`（若目前用戶端會使用）與本文件。
2. 執行 `python3 scripts/validate_skills.py`，先確認來源技能包通過本機驗證。
3. 根據實際 Agent 用戶端與使用者要求，決定全域或專案限定安裝；未指定時使用全域安裝。
4. 把來源路徑、解析後的完整目的地、準備安裝的四個技能名稱與共用術語文件列給使用者核對。
5. 以唯讀方式檢查目的地及四個同名技能是否已存在：
   - 全部不存在時，可建立必要目錄並安裝。
   - 已存在且內容完全相同時，不重複寫入，直接進入驗證。
   - 已存在但內容不同時，停止並顯示差異摘要。取得使用者更新確認後，先在技能掃描目錄外建立可復原備份，再只更新本技能包的四個目錄與共用術語文件。
   - 同名目錄無法確認來自 Learn-GAS 時，不得覆寫、合併或刪除。
6. 保留來源目錄結構與檔名，不把私人 Script ID、OAuth 憑證、API 金鑰、Token、`.clasprc.json` 或 `.clasp.json` 帶入安裝位置。
7. 完成檔案寫入後，逐一確認四個目的地 `SKILL.md`、其參考資料與 `learner-facing-terminology.md` 都存在。
8. 依下一節完成實際用戶端驗證。檔案存在但尚未出現在技能清單時，只能回報「檔案已放置，尚未完成載入驗證」，不得宣稱安裝完成。

## 安裝後驗證

驗證必須在 Learn-GAS 儲存庫外的新工作階段進行，確保技能不是因目前儲存庫的檔案而暫時可見。

### Claude Code

1. 如果安裝前 `~/.claude/skills/` 不存在，重新啟動 Claude Code。
2. 在指令選單輸入 `/`，確認下列四個技能名稱可以被選取：
   - `google-apps-script-project-development`
   - `google-apps-script-teaching`
   - `google-apps-script-debugging`
   - `google-docs-layout`
3. 執行 `/google-apps-script-project-development`，確認 Claude 能讀取技能內容。

### Codex

1. 使用 `/skills` 或 `$` 技能選擇器。
2. 確認四個 Learn-GAS 技能都出現在清單中，並核對載入路徑位於預期的 `~/.agents/skills/`。
3. 若更新未出現，重新啟動 Codex 後再驗證，不得只用檔案複製結果代替。

### Antigravity

1. 開啟新的 Antigravity 工作區或重新啟動目前工作階段。
2. 使用 `/skills` 檢查實際載入的本機與全域技能。
3. 確認四個 Learn-GAS 技能都出現在清單中，且來源是預期的 Antigravity 技能根目錄。

### 共同行為驗證

安裝清單驗證通過後，在新工作階段輸入：

```text
我想用 Google Apps Script 做一個自動化，但還不確定要做專案還是學習。
```

預期由 `google-apps-script-project-development` 作為共同分流入口，只先詢問要「做 Apps Script 專案」或「學習 Apps Script」，不應直接建立程式、遠端專案、觸發器或部署。

## 更新與移除

- 更新前重新執行來源驗證，並核對目前安裝路徑。
- 更新只限本技能包的四個技能目錄與 `learner-facing-terminology.md`，不得清理整個技能根目錄。
- 使用者未明確要求移除時，不得刪除任何已安裝技能。
- 移除前列出四個完整目的地並確認它們確實來自 Learn-GAS；取得明確確認後才可移除。
- 若共用的 `learner-facing-terminology.md` 可能被其他技能使用，先檢查引用關係，不得直接刪除。
- 完成更新或移除後，重新開啟工作階段並從實際技能清單驗證結果。

## 官方路徑參考

- [Claude Code：Skills](https://code.claude.com/docs/en/skills)
- [Claude Code：CLAUDE.md 與 AGENTS.md](https://code.claude.com/docs/en/memory)
- [OpenAI Codex：Skills](https://developers.openai.com/codex/skills)
- [OpenAI Codex：AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Google Antigravity：Agent Skills](https://antigravity.google/docs/skills)
- [Google Antigravity：Rules](https://antigravity.google/docs/rules-workflows)
