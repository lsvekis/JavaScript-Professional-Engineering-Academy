let attempts = 0;
const send = async () => { attempts++; throw Object.assign(new Error("400"), { status: 400 }); };
const transient = (e) => e.status === 503 || e.status === 429 || e.message === "timeout";
async function withRetry(fn, max = 3) {
  for (let i = 1; ; i++) {
    try { return await fn(); }
    catch (e) { if (!transient(e) || i >= max) throw e; }
  }
}
withRetry(send).catch((e) => { console.log("attempts: " + attempts); console.log("failed: " + e.message); });
