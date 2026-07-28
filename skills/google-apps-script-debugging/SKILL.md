---
name: google-apps-script-debugging
description: 診斷與修正 Google Apps Script 錯誤。當使用者提到除錯、錯誤訊息、執行失敗、結果不正確、權限問題、Script Properties、clasp 同步錯誤、觸發器失敗、Web App、Webhook、配額、重複執行或 Log 時使用。
---

# Google Apps Script 除錯

## 責任

本技能負責所有 Apps Script 教學與實際專案的重現、證據蒐集、錯誤分類、最小修正、回歸測試及遠端驗證。

## 執行順序

1. 先由 `google-apps-script-project-development` 執行共用的首次使用環境關卡。即使使用者第一次就是要求除錯，也不得略過；先保存現有錯誤證據，再進行唯讀健檢，缺少工具時才補齊。
2. 完整讀取並遵循 [全域除錯工作流程](references/debugging-workflow.md)。
3. 確認預期結果、實際結果、執行入口、函式、時間、時區、執行身分及最近已知正常版本。
4. 修改前保護 Git 與本機／遠端狀態，不覆蓋使用者既有變更。
5. 先重現，取得執行記錄或執行項目證據，一次驗證一個假設。
6. 建立最小失敗案例，完成最小修正並補回歸測試。
7. 本機驗證通過後建立 Git commit；需要 `clasp push`、觸發器或部署時，轉由 `google-apps-script-project-development` 顯示摘要並取得確認。

## 強制原則

- 不把「請使用者自己改程式」當成除錯方式。
- 不因權限錯誤直接加入最大 OAuth scopes。
- 不因同步錯誤使用強制推送。
- 不吞掉例外或永遠回傳成功。
- Log 必須有繁體中文脈絡、失敗步驟與下一個檢查方向。
- Log、測試、錯誤畫面與 Git 不得包含密碼、Token、OAuth 憑證、私人 ID、完整郵件或不必要個資。
- 修正後至少重跑原失敗案例、正常案例、錯誤案例與重複執行案例。
- 觸發器、Web App 與 Webhook 必須核對實際執行項目與 deployment，不只看編輯器中的最新程式。

## 完成標準

只有根因可說明、原失敗案例與回歸測試通過、中文 Log 足以診斷、權限沒有不必要擴張、Git 版本已建立，而且需要的遠端結果已查驗時，才能宣布完成。

使用者新增除錯、Log、測試或安全規則時，若沒有明確限定專案，預設更新為所有 Apps Script 專案共用規則。
