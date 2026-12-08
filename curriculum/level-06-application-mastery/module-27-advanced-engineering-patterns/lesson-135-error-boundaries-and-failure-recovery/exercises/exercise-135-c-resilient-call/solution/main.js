function withTimeout(promise, ms) {
  let timer;
  const timeout = new Promise((_, reject) => { timer = setTimeout(() => reject(new Error("timeout")), ms); });
  return Promise.race([promise, timeout]).finally(() => clearTimeout(timer));
}
async function resilientCall(fn, { attempts = 1, timeoutMs = 1000, fallback, isTransient = () => false } = {}) {
  let lastError, used = 0;
  for (let i = 1; i <= attempts; i++) {
    used = i;
    try { return { value: await withTimeout(fn(), timeoutMs), attempts: i, fallback: false }; }
    catch (e) { lastError = e; if (!isTransient(e)) break; }
  }
  if (fallback !== undefined) return { value: fallback, attempts: used, fallback: true };
  throw lastError;
}
const isTransient = (e) => e.message === "timeout" || e.message === "503";
let n = 0;
const sometimes = () => (++n < 3 ? Promise.reject(new Error("503")) : Promise.resolve("data"));
const never = () => new Promise(() => {});
const bad = () => Promise.reject(new Error("400"));
(async () => {
  console.log(await resilientCall(sometimes, { attempts: 3, timeoutMs: 50, isTransient }));
  console.log(await resilientCall(never, { attempts: 2, timeoutMs: 20, fallback: [], isTransient }));
  console.log(await resilientCall(bad, { attempts: 3, timeoutMs: 50, fallback: "cached", isTransient }));
  try { await resilientCall(bad, { attempts: 3, timeoutMs: 50, isTransient }); } catch (e) { console.log("rejected:", e.message); }
})();
