const wait = (ms) => new Promise((r) => setTimeout(r, ms));
async function resilientGet(path, { retries = 2, timeout = 1000 } = {}) {
  const attempts = retries + 1;
  for (let attempt = 1; attempt <= attempts; attempt++) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeout);
    let res;
    try {
      res = await fetch("https://api.example.com" + path, { signal: controller.signal });
    } catch (e) {
      res = null;
    } finally {
      clearTimeout(timer);
    }
    if (res && res.ok) return res.json();
    if (res && res.status !== 503) throw new Error("HTTP " + res.status);
    if (attempt < attempts) await wait(10);
  }
  throw new Error("Gave up after " + attempts + " attempts");
}
console.log("attempt " + (await resilientGet("/flaky?key=x&fails=1", { retries: 2, timeout: 200 })).attempt);
for (const path of ["/flaky?key=y&fails=5", "/products/77"]) {
  try {
    await resilientGet(path, { retries: 2, timeout: 200 });
  } catch (e) {
    console.log(e.message);
  }
}
