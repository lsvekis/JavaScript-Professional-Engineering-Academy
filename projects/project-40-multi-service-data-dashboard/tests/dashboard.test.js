// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
// The browser loads practice-api.js first as a script; in Node its values become globals the same way.
Object.assign(globalThis, require(path.join(__dirname, "../solution/practice-api.js")));
const lib = Object.assign({}, require(path.join(__dirname, "../solution/practice-api.js")), require(path.join(__dirname, "../solution/dashboard.js")));
const { API_BASE, ApiClient, HttpError, PRACTICE_DATA, apiFetch, createCache, offlineFetch, productStats, requestJson, sleep, withRetry } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: requestJson reads JSON", async () => {
  same(await ((await requestJson('/users')).map((u) => u.role)), ["admin", "editor", "viewer"]);
});
test("Stage 1: Typed errors: HTTP and timeout", async () => {
  same(await ([await requestJson('/users/9').catch((e) => [e.name, e.status, e.message]), await requestJson('/slow?ms=1500', { timeoutMs: 50 }).catch((e) => [e.name, e.message])]), [["HttpError", 404, "User 9 not found"], ["TimeoutError", "Timed out after 50 ms"]]);
});
test("Stage 1: Product statistics", () => {
  same(productStats(PRACTICE_DATA.products), {"count": 6, "inStock": 5, "stockValue": 674.38, "byCategory": {"home": 2, "office": 2, "outdoor": 2}});
});
test("Stage 2: Retrying a flaky service", async () => {
  same(await ((async () => { const seen = []; const r = await withRetry(() => requestJson('/flaky?key=t1&fails=2'), { delayMs: 1, onRetry: (x) => seen.push(x.attempt + ':' + x.waitMs) }); return [r.attempt, seen]; })()), [3, ["1:1", "2:2"]]);
});
test("Stage 2: Giving up, and not retrying a 404", async () => {
  same(await ((async () => { let calls = 0; const a = await withRetry(() => { calls++; return requestJson('/flaky?key=t2&fails=5'); }, { delayMs: 1 }).catch((e) => e.status); const first = calls; calls = 0; const b = await withRetry(() => { calls++; return requestJson('/users/9'); }, { delayMs: 1 }).catch((e) => e.status); return [a, first, b, calls]; })()), [503, 3, 404, 1]);
});
test("Stage 3: The cache expires", () => {
  same((() => { let t = 0; const c = createCache(100, () => t); c.set('a', 1); t = 50; const fresh = c.get('a'); t = 151; return [fresh, c.get('a') === undefined, c.size]; })(), [1, true, 0]);
});
test("Stage 3: ApiClient logs network, cache and retries", async () => {
  same(await ((async () => { const c = new ApiClient({ now: () => 0, delayMs: 1 }); await c.getJson('/users'); await c.getJson('/users'); await c.getJson('/flaky?key=t3&fails=1'); await c.getJson('/users/9').catch(() => {}); return [c.log.map((e) => e.source), Object.keys(c)]; })()), [["network", "cache", "retry", "network", "error"], []]);
});
