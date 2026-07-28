/**
 * 回傳基本的健康檢查資訊。
 *
 * 這個函式不讀取使用者資料，也不需要額外 OAuth 權限。
 */
function healthCheck(): { ok: boolean; timestamp: string } {
  return {
    ok: true,
    // 使用 ISO 格式，避免不同地區的日期格式造成誤解。
    timestamp: new Date().toISOString(),
  };
}
