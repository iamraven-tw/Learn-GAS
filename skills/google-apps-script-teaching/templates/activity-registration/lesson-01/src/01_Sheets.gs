const LESSON01_CONFIG_ = Object.freeze({
  sheetName: '活動報名資料',
  headers: ['姓名', 'Email', '活動場次', '處理狀態'],
  fixtureRows: [
    ['小明', 'xiaoming@example.com', '上午場', '待處理'],
    ['小美', 'xiaomei@example.com', '下午場', '待處理'],
  ],
  initialColumnWidths: [120, 240, 110, 110],
});

/**
 * 檢查第 1 課是否需要 Script Properties。
 *
 * @return {boolean} 本課設定是否可繼續。
 */
function checkLesson01Settings() {
  writeLessonLog_('開始', '準備檢查第 1 課設定');
  writeLesson01SettingsLog_();
  return true;
}

/**
 * 建立或安全更新「活動報名資料」工作表。
 *
 * 學生只需要從 Apps Script 函式選單執行這個入口。
 *
 * @return {{
 *   changed: boolean,
 *   created: boolean,
 *   dataRowCount: number,
 *   insertedCount: number,
 *   updatedCount: number
 * }} 執行結果。
 */
function setupLessonSheet() {
  return setupLessonSheet_(LESSON01_CONFIG_.sheetName);
}

/**
 * Agent 工程測試：驗證空白資料可以產生完整表頭與兩筆假資料。
 */
function testLesson01Normal() {
  writeLessonLog_('開始', '執行第 1 課正常測試');

  const plan = planLesson01Rows_([]);
  const expected = buildLesson01ExpectedValues_();

  assertLesson01_(
    JSON.stringify(plan.finalValues) === JSON.stringify(expected),
    '正常測試沒有產生預期的表頭與兩筆假資料',
  );
  assertLesson01_(plan.insertedCount === 2, '正常測試應新增兩筆假資料');

  writeLessonLog_('成功', '第 1 課正常測試通過｜資料筆數=2');
}

/**
 * Agent 工程測試：驗證錯誤輸入會在任何 Sheets 寫入前停止。
 */
function testLesson01Error() {
  writeLessonLog_('開始', '執行第 1 課錯誤測試');

  try {
    validateLesson01SheetName_('   ');
  } catch (error) {
    writeLessonLog_('成功', '第 1 課錯誤測試通過｜空白名稱已被拒絕');
    return;
  }

  throw new Error('錯誤測試失敗：空白工作表名稱沒有被拒絕');
}

/**
 * Agent 工程測試：驗證重複處理不會新增重複資料或刪除既有資料。
 */
function testLesson01Repeat() {
  writeLessonLog_('開始', '執行第 1 課重複測試');

  const existingRows = [
    LESSON01_CONFIG_.headers.slice(),
    ['王小華', 'wang@example.com', '上午場', '自行保留'],
  ];
  const firstPlan = planLesson01Rows_(existingRows);
  const secondPlan = planLesson01Rows_(firstPlan.finalValues);

  assertLesson01_(
    secondPlan.writes.length === 0,
    '重複執行後仍準備寫入重複資料',
  );
  assertLesson01_(
    secondPlan.finalValues[1][1] === 'wang@example.com',
    '重複執行不應刪除原有資料',
  );

  writeLessonLog_('成功', '第 1 課重複測試通過｜沒有新增重複資料');
}

/**
 * 實際建立或更新指定工作表。
 *
 * @param {string} sheetName 工作表名稱。
 * @return {{
 *   changed: boolean,
 *   created: boolean,
 *   dataRowCount: number,
 *   insertedCount: number,
 *   updatedCount: number
 * }} 執行結果。
 */
function setupLessonSheet_(sheetName) {
  writeLessonLog_('開始', '準備建立活動報名資料工作表');

  try {
    // 先驗證不可信輸入，避免錯誤資料碰觸試算表。
    validateLesson01SheetName_(sheetName);
    writeLesson01SettingsLog_();

    const spreadsheet = SpreadsheetApp.getActiveSpreadsheet();
    if (!spreadsheet) {
      throw new Error('目前專案沒有綁定可使用的 Google Sheets');
    }

    let sheet = spreadsheet.getSheetByName(sheetName);
    const created = sheet === null;

    if (created) {
      sheet = spreadsheet.insertSheet(sheetName);
    }

    const currentValues = readLesson01Values_(sheet);
    const plan = planLesson01Rows_(currentValues);

    applyLesson01Plan_(sheet, plan);

    // 只有第一次初始化版面時設定欄寬；日後重跑保留手動調整。
    if (created || currentValues.length === 0) {
      applyLesson01InitialLayout_(sheet);
    }

    if (plan.writes.length === 0) {
      writeLessonLog_('略過', '工作表已符合本課內容｜沒有新增重複資料');
    } else {
      writeLessonLog_(
        '成功',
        '已完成活動報名資料工作表｜資料筆數=2｜其他資料保持不變',
      );
    }

    return {
      changed: plan.writes.length > 0,
      created,
      dataRowCount: LESSON01_CONFIG_.fixtureRows.length,
      insertedCount: plan.insertedCount,
      updatedCount: plan.updatedCount,
    };
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    writeLessonLog_(
      '失敗',
      `無法建立活動報名資料工作表｜原因=${message}｜請先停止並檢查執行記錄`,
    );
    throw error;
  }
}

/**
 * 輸出本課不需要 Script Properties 的設定檢查結果。
 */
function writeLesson01SettingsLog_() {
  writeLessonLog_(
    '設定',
    '本課不需要 Script Properties｜未在程式中硬寫私人 ID 或秘密',
  );
}

/**
 * 驗證工作表名稱。
 *
 * @param {string} sheetName 工作表名稱。
 */
function validateLesson01SheetName_(sheetName) {
  if (typeof sheetName !== 'string' || sheetName.trim() === '') {
    throw new Error('工作表名稱不可空白');
  }
}

/**
 * 讀取 A 到 D 欄的實際資料，忽略其他欄位造成的空白尾列。
 *
 * @param {GoogleAppsScript.Spreadsheet.Sheet} sheet 工作表。
 * @return {Array<Array<string>>} 目前 A 到 D 欄資料。
 */
function readLesson01Values_(sheet) {
  const lastRow = sheet.getLastRow();
  if (lastRow < 1) {
    return [];
  }

  const values = sheet
    .getRange(1, 1, lastRow, LESSON01_CONFIG_.headers.length)
    .getDisplayValues();

  while (
    values.length > 0 &&
    values[values.length - 1].every((value) => String(value).trim() === '')
  ) {
    values.pop();
  }

  return values;
}

/**
 * 規劃最小必要寫入，只更新表頭與可明確辨識的兩筆假資料。
 *
 * 不相關的既有資料列會完整保留，也不會因重跑而重複追加假資料。
 *
 * @param {Array<Array<string>>} currentValues 目前 A 到 D 欄資料。
 * @return {{
 *   finalValues: Array<Array<string>>,
 *   writes: Array<{row: number, values: Array<string>}>,
 *   insertedCount: number,
 *   updatedCount: number
 * }} 寫入計畫。
 */
function planLesson01Rows_(currentValues) {
  const finalValues = currentValues.map((row) =>
    LESSON01_CONFIG_.headers.map((_header, index) =>
      index < row.length ? row[index] : '',
    ),
  );
  const writes = [];
  let insertedCount = 0;
  let updatedCount = 0;

  if (
    finalValues.length === 0 ||
    !lesson01RowsEqual_(finalValues[0], LESSON01_CONFIG_.headers)
  ) {
    finalValues[0] = LESSON01_CONFIG_.headers.slice();
    writes.push({ row: 1, values: LESSON01_CONFIG_.headers.slice() });
    updatedCount += 1;
  }

  const emailToRowIndex = {};
  for (let index = 1; index < finalValues.length; index += 1) {
    const email = normalizeLesson01Email_(finalValues[index][1]);
    if (email && emailToRowIndex[email] === undefined) {
      emailToRowIndex[email] = index;
    }
  }

  for (const fixtureRow of LESSON01_CONFIG_.fixtureRows) {
    const email = normalizeLesson01Email_(fixtureRow[1]);
    const existingIndex = emailToRowIndex[email];

    if (existingIndex === undefined) {
      finalValues.push(fixtureRow.slice());
      const newIndex = finalValues.length - 1;
      emailToRowIndex[email] = newIndex;
      writes.push({ row: newIndex + 1, values: fixtureRow.slice() });
      insertedCount += 1;
      continue;
    }

    if (!lesson01RowsEqual_(finalValues[existingIndex], fixtureRow)) {
      finalValues[existingIndex] = fixtureRow.slice();
      writes.push({ row: existingIndex + 1, values: fixtureRow.slice() });
      updatedCount += 1;
    }
  }

  return {
    finalValues,
    writes,
    insertedCount,
    updatedCount,
  };
}

/**
 * 將規劃好的最小變更寫入工作表。
 *
 * @param {GoogleAppsScript.Spreadsheet.Sheet} sheet 工作表。
 * @param {{
 *   writes: Array<{row: number, values: Array<string>}>
 * }} plan 寫入計畫。
 */
function applyLesson01Plan_(sheet, plan) {
  for (const write of plan.writes) {
    sheet
      .getRange(write.row, 1, 1, LESSON01_CONFIG_.headers.length)
      .setValues([write.values]);
  }
}

/**
 * 只在第一次初始化時建立容易閱讀的基本版面。
 *
 * @param {GoogleAppsScript.Spreadsheet.Sheet} sheet 工作表。
 */
function applyLesson01InitialLayout_(sheet) {
  sheet
    .getRange(1, 1, 1, LESSON01_CONFIG_.headers.length)
    .setFontWeight('bold')
    .setBackground('#d9ead3');
  sheet.setFrozenRows(1);

  LESSON01_CONFIG_.initialColumnWidths.forEach((width, index) => {
    sheet.setColumnWidth(index + 1, width);
  });
}

/**
 * 建立本課完整預期資料。
 *
 * @return {Array<Array<string>>} 表頭與兩筆假資料。
 */
function buildLesson01ExpectedValues_() {
  return [
    LESSON01_CONFIG_.headers.slice(),
    ...LESSON01_CONFIG_.fixtureRows.map((row) => row.slice()),
  ];
}

/**
 * 比較兩列資料是否完全一致。
 *
 * @param {Array<string>} actual 實際資料。
 * @param {Array<string>} expected 預期資料。
 * @return {boolean} 是否一致。
 */
function lesson01RowsEqual_(actual, expected) {
  return expected.every(
    (value, index) => String(actual[index] || '') === String(value),
  );
}

/**
 * 將 Email 轉成可穩定比對的格式。
 *
 * @param {*} value 原始值。
 * @return {string} 正規化後的 Email。
 */
function normalizeLesson01Email_(value) {
  return String(value || '').trim().toLowerCase();
}

/**
 * 提供不依賴外部測試框架的最小斷言。
 *
 * @param {boolean} condition 是否符合預期。
 * @param {string} message 失敗時的繁體中文訊息。
 */
function assertLesson01_(condition, message) {
  if (!condition) {
    throw new Error(message);
  }
}
