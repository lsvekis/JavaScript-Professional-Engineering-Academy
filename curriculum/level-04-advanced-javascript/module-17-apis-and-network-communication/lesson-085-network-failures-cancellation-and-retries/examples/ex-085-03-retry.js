const wait = (ms) => new Promise((r) => setTimeout(r, ms));
async function getWithRetry(url, { retries = 3, base = 10 } = {}) {
  for (let attempt = 1; ; attempt++) {
    const res = await fetch(url);
    const temporary = res.status === 503 || res.status === 429;
    if (!temporary || attempt > retries) return { status: res.status, attempts: attempt };
    const delay = base * 2 ** (attempt - 1);
    console.log("attempt " + attempt + " got " + res.status + ", waiting " + delay + " ms");
    await wait(delay);
  }
}
console.log(await getWithRetry("https://api.example.com/flaky?key=a&fails=2"));
console.log(await getWithRetry("https://api.example.com/status/404"));
