const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function withRetry(fn, { attempts = 3, baseMs = 20 } = {}) {
  for (let i = 1; ; i++) {
    try { return await fn(i); }
    catch (e) {
      const transient = e.status === 503 || e.name === "TypeError";
      if (!transient || i >= attempts) throw e;
      console.log("attempt " + i + " failed (" + e.status + "), waiting " + baseMs * 2 ** (i - 1) + " ms");
      await sleep(baseMs * 2 ** (i - 1));
    }
  }
}
async function getFlaky() {
  const res = await fetch("https://api.example.com/flaky?key=lesson135&fails=2");
  if (!res.ok) throw Object.assign(new Error("HTTP " + res.status), { status: res.status });
  return res.json();
}
withRetry(getFlaky).then((data) => console.log("ok on attempt", data.attempt)).catch((e) => console.log("gave up:", e.message));
