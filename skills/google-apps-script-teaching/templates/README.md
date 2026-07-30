# 教學程式模板

這個目錄保存已完成工程測試與使用者 UI 驗收的 Apps Script 教材程式。教學開始時，Agent 應直接取用這些模板，不得依教案重新生成同一套業務程式。

## 目錄

- `catalog.json`：模板狀態、來源版本與應包含的檔案。
- `beginner/`：第一階段五個生活應用的完整已驗收程式。
- `activity-registration/`：第二階段「活動報名與通知系統」逐課累積快照。

第一階段模板只包含可公開重用的 `.claspignore`、`.gs` 與 `appsscript.json`。不包含 `.clasp.json`、OAuth 憑證、Script Properties 實際值、私人網址或 Google 資源 ID。

## 使用方式

由 Agent 在 Learn-GAS 儲存庫執行：

```bash
python3 skills/google-apps-script-teaching/scripts/materialize_template.py \
  --template beginner/expense-tracker \
  --destination /絕對路徑/GoogleAppsScript/expense-tracker
```

工具只複製登錄在 `catalog.json` 的程式檔。若目的地已有內容相同的檔案會安全略過；若同一路徑已有不同內容則停止，不會覆寫。

第二階段 `activity-registration/lesson-XX` 第一次具現化時，工具還會自動從安全範本建立 `docs/course-progress.md`。進度檔一旦存在就完整保留，不與範本比對或覆寫；後續由 Agent 使用 `scripts/update_course_progress.py` 更新可驗證狀態。學生不需要手動維護，單純下載技能包也不會自行執行程式。

若 Agent 已經取得遠端建立確認，並由 `clasp create` 產生全新的空白 `src/Code.gs` 與初始 `src/appsscript.json`，可在先用 `--dry-run` 核對後增加：

```bash
--replace-clasp-bootstrap
```

這個選項只接受可辨識的空白 `myFunction()`、沒有進階服務或額外設定的初始 manifest，而且 `src/` 不能有其他程式。條件不符就停止，不會把既有專案誤當成空白專案。

模板只準備本機程式。建立遠端 Google 檔案、`clasp push`、觸發器、部署與 GitHub 發布仍需依個別確認規則處理。

## 維護規則

1. 已有 `validated` 模板時，教學專案必須先取用模板，再執行本機與遠端驗收；不得重新撰寫同名案例。
2. 修正模板時，先在獨立學生專案完成回歸與 UI 驗收，再更新模板、來源 commit 與驗證器。
3. 第二階段每課完成全部驗收後，將當時完整的累積 `src/` 快照收錄為 `activity-registration/lesson-XX`，讓新學生可直接使用該課已驗收版本。
4. `pending` 代表尚未完成真實驗收，不能當成可發放模板，也不能用草稿程式冒充。
5. 第二階段課程進度由模板工具首次建立、受控進度工具持續更新；測試必須涵蓋首次建立、既有檔案保留、相同狀態重跑與私人資料拒絕。
6. 正式公開 GitHub 前仍須決定授權條款，並重新檢查測試題庫、範例資料與第三方參考內容的公開使用條件。
