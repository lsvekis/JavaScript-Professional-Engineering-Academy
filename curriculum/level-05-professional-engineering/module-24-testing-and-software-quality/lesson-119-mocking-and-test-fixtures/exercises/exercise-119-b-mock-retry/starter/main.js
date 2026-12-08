const { assert, fn } = academy;
async function withRetry(task, attempts = 3) {
  let lastError;
  for (let i = 0; i < attempts; i++) {
    try { return await task(); } catch (e) { lastError = e; }
  }
  throw lastError;
}
const t = academy.tests();
// Write two tests:
//   "retries until success": a mock that rejects twice then resolves "ok" -> result "ok", callCount 3
//   "gives up after 3 attempts": a mock that always rejects Error("down") -> withRetry rejects with message "down", callCount 3
// Hint: let n = 0; fn(async () => { n++; if (n < 3) throw new Error("busy"); return "ok"; })
t.run();
