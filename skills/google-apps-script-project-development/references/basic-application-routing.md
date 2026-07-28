# 第一版：免費基礎應用分流

## 目的

共用開發環境關卡已觸發並完成電腦層唯讀健檢後，先決定使用者要建立實際專案、接管既有 Apps Script、遷移 Excel VBA／既有自動化，或進入教學模式。目標確定後，必須回到環境關卡完成該專案的目錄、Git、忽略規則與專案內 `clasp`，才可開始實作或除錯。

第一版只提供個人 Google 帳號可以完成的基礎能力。使用者不需要信用卡、付費 Google Workspace、Workspace 管理員身分、標準 Google Cloud 專案或公開 Marketplace 審查。

使用者若已有付費 Workspace，仍可使用本技能，但技能不得讓第一版流程依賴付費方案才有的能力或較高配額。

## 免費資格判斷

一項能力必須同時符合以下條件，才能列入第一版：

1. 個人 Google 帳號可使用。
2. 不需訂閱付費 Workspace。
3. 不需 Workspace 管理員權限。
4. 不需綁定信用卡或啟用 Cloud Billing。
5. 不需標準 Google Cloud 專案、自訂 OAuth Client 或公開 OAuth 驗證。
6. 可使用 Apps Script 內建服務完成。
7. 能在個人帳號配額內合理測試與使用。

Apps Script 配額可能改變。每次建立可能接近配額的郵件、排程、檔案或 Web App 專案前，重新查閱 [Apps Script 配額](https://developers.google.com/apps-script/guides/services/quotas)，以 Consumer accounts 欄位作為第一版設計基線。

如果免費資格不明，Agent 必須先查證。無法確認時不要假設免費，將需求標記為「下一版候選」。

## 電腦層健檢後的第一個問題

完整顯示以下選項：

> 電腦的基礎環境已檢查完成。接下來你想要：
>
> 1. 建立實際專案
> 2. 接管既有 Apps Script
> 3. 遷移 Excel VBA／既有自動化
> 4. 進入教學模式

不要在同一題加入進階服務、付費方案或技術架構選項。

## 分支一：建立免費基礎專案

接著詢問：

> 你最想完成哪一種結果？
>
> 1. 自動處理試算表或文件
> 2. 建立表單與後續處理流程
> 3. 自動處理 Gmail、Calendar 或 Drive
> 4. 定時或事件發生時自動執行
> 5. 建立簡單 Web App
> 6. 接收簡單 Webhook
> 7. 串接多個免費 Google 服務
> 8. 我不確定，請 Agent 根據需求判斷

使用者可選一個主要結果，再補充其他需要的服務。不要要求初學者先決定獨立式、綁定型或部署架構；Agent 根據需求提出建議。

### 允許的服務

| 類型 | 第一版可使用 |
|---|---|
| 試算表 | `SpreadsheetApp` |
| 文件 | `DocumentApp` |
| 表單 | `FormApp` |
| 簡報 | `SlidesApp` |
| 雲端檔案 | `DriveApp` |
| 郵件 | `GmailApp`、`MailApp` |
| 日曆 | `CalendarApp` |
| 執行與觸發 | `ScriptApp`、簡單觸發器、安裝型觸發器 |
| 基礎儲存與控制 | `PropertiesService`、`CacheService`、`LockService` |
| 工具 | `Utilities` |
| 網頁輸出 | `HtmlService`、`ContentService` |

同一個專案可以使用多個內建服務。

### Agent 必須整理的需求

- 使用者想解決的問題。
- 輸入資料從哪裡來。
- 預期產生什麼結果。
- 需要哪些免費內建服務。
- 手動、選單、事件、排程或 HTTP 啟動。
- 只供自己使用，還是與指定測試者共享。
- 使用哪一份新建測試資料。
- 可肉眼確認的成功標準。

## 分支二：接管既有基礎專案

Agent 先做唯讀盤點：

- 專案類型、來源檔與 `appsscript.json`。
- 是否使用 `enabledAdvancedServices`。
- 是否連接標準 Google Cloud 專案。
- 是否使用外部 API、付費服務、管理員權限、Add-on、Chat App 或 API executable。
- 是否已有觸發器、Web App 或 deployment。
- 本機與遠端目標是否能確認。

若專案完全落在第一版範圍內，才繼續接管流程。

接管後續必須使用 [建立／接管／遷移流程](project-mode-workflows.md) 中的「接管既有 Apps Script」，先建立唯讀盤點、可回復基線與既有行為測試，再進行修改。

若發現進階或付費依賴：

1. 不刪除、不降級，也不擅自改成基礎版本。
2. 說明超出第一版的項目。
3. 將它標記為下一版候選。
4. 若能安全分離出純基礎部分，先提出範圍供使用者決定。

## 分支三：教學模式

第一版只維護一條固定路線：

1. Sheets 基礎讀寫。
2. Script Properties 與設定檢查。
3. Forms 收集資料與資料驗證。
4. Sheets 批次處理資料。
5. Docs／Drive 產生文件。
6. Gmail 寄送測試郵件。
7. 表單或時間觸發器。
8. 簡單 Web App／Webhook。

不開設多條進階選修，也不在中途加入外部 API、付費服務或管理員功能。

使用者選擇教學模式後，轉由 `google-apps-script-teaching` 執行教學案例、中文 Log、測試與 Agent-first 上傳循環；專案環境與遠端操作仍由本技能處理。

## 分支四：遷移 Excel VBA／既有自動化

遷移流程的第一步只進行唯讀盤點與可行性分類，不在尚未確認範圍前承諾直接完成遷移：

- 盤點來源檔、VBA 模組、工作表、表單、排程及外部依賴。
- 區分可改寫為 Apps Script 內建服務的部分，以及需要 Microsoft、進階 Google 服務、外部 API 或桌面能力的部分。
- 列出資料搬移、權限、行為差異及測試風險。
- 提出可先完成的免費基礎範圍，取得使用者確認後才進入實作。

大型 VBA 遷移及含複雜外部依賴的既有自動化仍屬下一版範圍。

使用者確認可先完成的免費基礎範圍後，必須使用 [建立／接管／遷移流程](project-mode-workflows.md) 中的「遷移 Excel VBA／既有自動化」，建立行為對照表並分階段驗證。

## 第一版允許的架構

- 獨立 Apps Script 專案。
- 綁定 Google Sheets、Docs、Slides 或 Forms 的專案。
- 手動函式或自訂選單。
- 簡單觸發器與安裝型觸發器。
- 時間型排程。
- 簡單 Web App。
- 不處理敏感資料的基礎 Webhook 接收器。

## 第一版延後項目

以下功能不代表一定收費，但因為需要進階權限、Cloud 設定、發布流程或更複雜維護，統一留到下一版：

- 進階 Google 服務。
- 外部 API 與第三方 OAuth。
- Google Chat App。
- Google Workspace Add-on 與 Marketplace。
- Workspace Admin SDK 與網域管理。
- API executable。
- 標準 Google Cloud 專案與自訂 OAuth Client。
- Vertex AI、BigQuery、Cloud SQL。
- 大型 VBA 完整遷移、桌面 UI 與複雜外部依賴。
- 大型既有專案與高流量後端。

需要信用卡、付費訂閱、Workspace Business／Enterprise、管理員權限或付費 SaaS 的功能也一律延後。

## 安全預設

- 使用新建的練習檔案、測試表單與測試資料夾。
- Gmail 教學只能寄到使用者自行設定的 `TEST_EMAIL`；實際寄送前再次取得確認，並以狀態檢查避免重複寄送。
- Calendar 使用清楚標記的測試行程。
- 觸發器建立前顯示函式、事件、帳號與頻率，並取得使用者確認。
- Web App 部署前說明執行身分、存取者與資料範圍，並取得使用者確認。
- 公開 Webhook 教學只能使用專用測試 Token 與假資料；完成驗證後預設封存公開測試 deployment。
- Webhook 第一版不得接收密碼、付款資料、OAuth 權杖或其他敏感個資。
- 未經確認，不修改使用者既有的真實文件、郵件、日曆或 Drive 結構。

## Web App／Webhook 限制

第一版只處理低流量、短時間執行、可明確驗證的用途：

- 簡單 HTML 頁面。
- 表單或查詢結果。
- JSON／文字回應。
- 不含敏感資料的 `GET`／`POST`。

若需求包含高流量、長時間工作、背景佇列、複雜驗證、付款、敏感資料或正式 SLA，說明 Apps Script 不適合作為第一版後端並停止該分支。

## 分流完成標準

Agent 必須回報：

- 選擇建立、接管、遷移盤點或教學模式。
- 需求是否完整落在免費第一版範圍。
- 使用的內建服務。
- 專案入口與預期使用者。
- 是否需要觸發器或 Web App；這些操作目前是否仍待確認。
- 明確寫出沒有使用付費方案、管理員功能、進階服務或外部付費 API。

通過後才能進入專案架構與實作。
