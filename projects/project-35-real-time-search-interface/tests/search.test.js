// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/search.js")));
const { CATALOG, createSearchService, debounce, highlightParts, moveSelection, normalize, searchCatalog } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Ranking", () => {
  same(['java', 'patterns', 'rina', '  Tomas   CANVAS '].map((q) => searchCatalog(q, CATALOG).map((b) => b.id)), [[1, 3], [6, 1], [1, 4], [7]]);
});
test("Stage 1: Empty and unmatched queries", () => {
  same([searchCatalog('   ', CATALOG).length, searchCatalog('zzz', CATALOG).length], [0, 0]);
});
test("Stage 2: Debounce keeps only the last call", async () => {
  same(await (await new Promise((resolve) => { const calls = []; const d = debounce((x) => calls.push(x), 20); d(1); d(2); d(3); setTimeout(() => resolve(calls), 80); })), [3]);
});
test("Stage 2: The service answers and can be cancelled", async () => {
  same(await ((async () => { const svc = createSearchService(CATALOG, 30); const ok = (await svc('canvas')).map((b) => b.title); const c = new AbortController(); const p = svc('java', c.signal); c.abort(); return [ok, await p.catch((e) => e.name)]; })()), [["Learning Canvas"], "AbortError"]);
});
test("Stage 3: Highlight parts", () => {
  same([highlightParts('The Java Coffee Guide', 'java'), highlightParts('a+b', '+').length, highlightParts('Async', '')], [[{"text": "The ", "mark": false}, {"text": "Java", "mark": true}, {"text": " Coffee Guide", "mark": false}], 3, [{"text": "Async", "mark": false}]]);
});
test("Stage 3: Moving the selection", () => {
  same([moveSelection(-1, 'ArrowDown', 3), moveSelection(2, 'ArrowDown', 3), moveSelection(0, 'ArrowUp', 3), moveSelection(-1, 'ArrowUp', 3), moveSelection(1, 'End', 3), moveSelection(1, 'x', 3), moveSelection(0, 'ArrowDown', 0)], [0, 0, 2, 2, 2, 1, -1]);
});
