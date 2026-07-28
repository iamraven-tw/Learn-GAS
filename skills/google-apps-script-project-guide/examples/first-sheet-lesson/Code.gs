/**
 * 建立第一個 Google Sheets 自動化練習。
 *
 * 重複執行時會重設同一張練習工作表，因此不會一直新增重複資料。
 */
function setupLessonSheet() {
  const sheetName = '活動報名資料';
  console.info(`[開始] 準備建立練習工作表｜名稱=${sheetName}`);

  try {
    // 取得這個綁定型 Apps Script 專案所屬的試算表。
    const spreadsheet = SpreadsheetApp.getActiveSpreadsheet();

    // 優先沿用既有工作表；找不到時才建立新的工作表。
    const sheet =
      spreadsheet.getSheetByName(sheetName) ||
      spreadsheet.insertSheet(sheetName);

    const values = [
      ['姓名', 'Email', '活動場次', '處理狀態'],
      ['小明', 'xiaoming@example.com', '上午場', '待處理'],
      ['小美', 'xiaomei@example.com', '下午場', '待處理'],
    ];

    // 清除舊內容後一次寫入二維陣列，讓重複執行得到相同結果。
    sheet.clearContents();
    sheet.getRange(1, 1, values.length, values[0].length).setValues(values);

    console.info(
      `[成功] 已完成練習工作表｜名稱=${sheetName}｜資料筆數=${values.length - 1}`,
    );
  } catch (error) {
    // 加上中文脈絡後再拋出，讓執行記錄保留可診斷的錯誤。
    const message = error instanceof Error ? error.message : String(error);
    console.error(`[失敗] 無法建立練習工作表｜原因=${message}`);
    throw error;
  }
}
