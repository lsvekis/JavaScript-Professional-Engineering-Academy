// resilientCall(fn, { attempts, timeoutMs, fallback, isTransient }) -> Promise
//   Each attempt calls fn() and races it against a timeout that rejects with Error("timeout").
//   If an attempt fails with an error for which isTransient(err) is true and attempts remain, try again.
//   If all attempts fail, or a non-transient error happens: resolve with fallback when it is not undefined,
//   otherwise reject with the last error.
//   Resolves with { value, attempts: <number of attempts used>, fallback: <true if fallback used> }.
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
})().catch((e) => console.log(e.message));
