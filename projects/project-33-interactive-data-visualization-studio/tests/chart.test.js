// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/chart.js")));
const { SAMPLE_TEXT, barLayout, linePoints, niceMax, parseData, r1, summarize } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Parsing rows", () => {
  same(parseData(SAMPLE_TEXT).rows.map((r) => r.label + '=' + r.value), ["Mon=12", "Tue=18", "Wed=9", "Thu=20", "Fri=15"]);
});
test("Stage 1: Errors name the line", () => {
  same(parseData('A,1\n\nB,two\n,4\nC').errors, ["Line 3: value must be a number", "Line 4: label is missing", "Line 5: value must be a number"]);
});
test("Stage 1: Nice axis maximum", () => {
  same([37, 20, 120, 4, 0.3, 0].map(niceMax), [50, 20, 200, 5, 0.5, 1]);
});
test("Stage 2: Bar layout", () => {
  same(barLayout(parseData(SAMPLE_TEXT).rows, 300, 200).slice(0, 2), [{"label": "Mon", "value": 12, "x": 6, "y": 80, "w": 48, "h": 120}, {"label": "Tue", "value": 18, "x": 66, "y": 20, "w": 48, "h": 180}]);
});
test("Stage 3: Line points", () => {
  same(linePoints(parseData(SAMPLE_TEXT).rows, 300, 200), "30,80 90,20 150,110 210,0 270,50");
});
test("Stage 3: Summary", () => {
  same([summarize(parseData(SAMPLE_TEXT).rows), summarize([])], [{"total": 74, "average": 14.8, "highest": "Thu"}, null]);
});
