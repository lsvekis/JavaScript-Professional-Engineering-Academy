// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/perf.js")));
const { RESOURCES, analyzeResources, benchmark, checkBudget, compare, formatMs, r2, stats } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Statistics", () => {
  same([stats([120, 210, 640, 180, 900, 40, 160, 1240]), stats([3, 1, 2]).median, stats([])], [{"count": 8, "min": 40, "max": 1240, "mean": 436.25, "median": 195, "p95": 1240}, 2, null]);
});
test("Stage 1: Formatting times", () => {
  same([formatMs(0.4213), formatMs(195), formatMs(1240), formatMs(999.96)], ["0.42 ms", "195.0 ms", "1.24 s", "1000.0 ms"]);
});
test("Stage 2: Resource audit", () => {
  same((() => { const a = analyzeResources(RESOURCES); return [a.totalKB, a.requests, a.byType, a.slowest, a.issues]; })(), [1063, 8, {"document": 18, "css": 64, "script": 447, "image": 486, "font": 48}, ["analytics.js", "hero.jpg", "app-vendor.js"], ["Load app-vendor.js with defer or async (it blocks rendering).", "Split app-vendor.js (310 KB); scripts over 250 KB delay interaction.", "Compress hero.jpg (480 KB).", "analytics.js took 1,240 ms. Load it later or remove it."]]);
});
test("Stage 2: Budget", () => {
  same(checkBudget(analyzeResources(RESOURCES), { totalKB: 800, scriptKB: 450, imageKB: 300, requests: 10 }).map((r) => r.metric + ':' + r.ok), ["Total size:false", "JavaScript:true", "Images:false", "Requests:true"]);
});
test("Stage 3: Benchmark with a fake clock", () => {
  same((() => { let t = 0; let calls = 0; const samples = benchmark(() => { calls++; t += 5; }, { iterations: 4, now: () => t }); return [samples, calls]; })(), [[5, 5, 5, 5], 5]);
});
test("Stage 3: Comparing", () => {
  same([compare('A', [10, 12, 11], 'B', [2, 3, 2]), compare('A', [1, 2, 3], 'B', [10, 11, 12]), compare('A', [10, 10], 'B', [10.5, 10.5])], ["B is 5.5× faster than A", "A is 5.5× faster than B", "No clear difference between A and B"]);
});
