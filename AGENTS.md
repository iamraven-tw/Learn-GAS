# 協作規則

- 請使用繁體中文回覆與撰寫文件。
- 新增一般工具程式時，優先使用 TypeScript 或 Python。
- Apps Script 執行程式預設使用依功能分檔的 `.gs`；只有完整建立 TypeScript 與 bundler 建置流程時才使用 `.ts`，不得直接將原始 `.ts` 交給 clasp 推送。
- 程式碼必須包含必要的繁體中文註解。
- 不得提交 `.clasprc.json`、OAuth 憑證、API 金鑰、存取權杖或私人 Script ID。
- 修改 Apps Script OAuth scopes 時，採用完成需求所需的最小權限。
- 執行 `clasp push`、部署、建立 GitHub 遠端或公開發布前，必須先取得使用者確認。
- 對使用者第一次提到 `clasp push` 時，先說明它是把本機已完成並通過測試的程式與資訊清單同步到指定 Apps Script 專案，不等於執行程式、寄信、建立觸發器或部署；固定稱為「推送到Apps Script(clasp push)」，不得只丟出英文命令。
