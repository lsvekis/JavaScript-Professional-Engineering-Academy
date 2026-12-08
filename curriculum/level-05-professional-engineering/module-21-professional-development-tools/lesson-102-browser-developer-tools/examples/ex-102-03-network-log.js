const log = [];
async function loggedFetch(url, options = {}) {
  const started = performance.now();
  const res = await fetch(url, options);
  log.push({ method: options.method || "GET", path: new URL(url).pathname, status: res.status, slow: performance.now() - started > 100 });
  return res;
}
await loggedFetch("https://api.example.com/products/1");
await loggedFetch("https://api.example.com/products/99");
await loggedFetch("https://api.example.com/slow?ms=150");
await loggedFetch("https://api.example.com/todos", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" });
for (const r of log) console.log(r.method.padEnd(5), r.path.padEnd(13), r.status, r.slow ? "(slow)" : "");
