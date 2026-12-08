// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
// The browser loads practice-api.js first as a script; in Node its values become globals the same way.
Object.assign(globalThis, require(path.join(__dirname, "../solution/practice-api.js")));
const lib = Object.assign({}, require(path.join(__dirname, "../solution/practice-api.js")), require(path.join(__dirname, "../solution/explorer.js")));
const { API_BASE, PRACTICE_DATA, addToHistory, apiFetch, bodyShape, buildUrl, describeStatus, offlineFetch, sendRequest } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Building URLs", () => {
  same([buildUrl('/products', 'category=office&sort=price'), buildUrl('/users', '  '), buildUrl('/products', '=x&q=lamp')], ["https://api.example.com/products?category=office&sort=price", "https://api.example.com/users", "https://api.example.com/products?q=lamp"]);
});
test("Stage 1: Status codes in words", () => {
  same([200, 201, 301, 404, 503, 0].map(describeStatus), ["200 OK · success", "201 · success", "301 · redirect", "404 · client error", "503 · server error", "0 · network error"]);
});
test("Stage 2: A successful request", async () => {
  same(await ((async () => { const r = await sendRequest(API_BASE + '/products?category=office&sort=price'); return [r.status, r.ok, r.total, r.body.map((p) => p.name)]; })()), [200, true, "2", ["Gel pens", "Notebook"]]);
});
test("Stage 2: An error response is returned, not thrown", async () => {
  same(await ((async () => { const r = await sendRequest(API_BASE + '/users/9'); return [r.status, r.ok, r.body.error]; })()), [404, false, "User 9 not found"]);
});
test("Stage 2: A network failure becomes status 0", async () => {
  same(await ((async () => { const r = await sendRequest('https://api.example.com/x', async () => { throw new TypeError('Failed to fetch'); }); return [r.status, r.body]; })()), [0, "Failed to fetch"]);
});
test("Stage 3: Body shapes", () => {
  same([bodyShape([1, 2]), bodyShape([1]), bodyShape({ a: 1, b: 2 }), bodyShape({ a: 1 }), bodyShape('Hello')], ["Array of 2 items", "Array of 1 item", "Object with 2 keys", "Object with 1 key", "Text (5 characters)"]);
});
test("Stage 3: History: newest first, no duplicates, at most 5", () => {
  same((() => { let h = []; for (const u of ['a', 'b', 'c', 'a', 'd', 'e', 'f']) h = addToHistory(h, { url: u }); return h.map((x) => x.url); })(), ["f", "e", "d", "a", "c"]);
});
