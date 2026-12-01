// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/sales.js")));
const { SALES_CSV, growth, monthlyRevenue, parseCsv, ranked, revenue, sumBy, totalRevenue, uniqueValues } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Parsing gives 8 rows with numbers", () => {
  same((() => { const { rows, errors } = parseCsv(SALES_CSV); return [rows.length, errors, rows[0]]; })(), [8, [], {"date": "2026-07-03", "region": "North", "rep": "Ana", "product": "Widget", "units": 10, "unitPrice": 4.5}]);
});
test("Stage 1: Blank lines are skipped and bad lines reported", () => {
  same((() => { const r = parseCsv('a,units,unitPrice\n\nx,2,3\ny,two,3\nz,1'); return [r.rows.length, r.errors]; })(), [1, [4, 5]]);
});
test("Stage 1: Row revenue", () => {
  same([revenue({ units: 3, unitPrice: 19.99 }), revenue({ units: 10, unitPrice: 4.5 })], [59.97, 45]);
});
test("Stage 1: Total revenue", () => {
  same(totalRevenue(parseCsv(SALES_CSV).rows), 466.41);
});
test("Stage 2: Distinct reps", () => {
  same(uniqueValues(parseCsv(SALES_CSV).rows, 'rep'), ["Ana", "Ben", "Cy", "Dee"]);
});
test("Stage 2: Revenue by region", () => {
  same(sumBy(parseCsv(SALES_CSV).rows, 'region'), {"North": 196.44, "South": 113.97, "East": 156});
});
test("Stage 2: Ranked by rep", () => {
  same(ranked(sumBy(parseCsv(SALES_CSV).rows, 'rep')).map((r) => r.key), ["Ana", "Ben", "Dee", "Cy"]);
});
test("Stage 3: Monthly revenue in order", () => {
  same(monthlyRevenue(parseCsv(SALES_CSV).rows), [{"month": "2026-07", "total": 136.47}, {"month": "2026-08", "total": 153.98}, {"month": "2026-09", "total": 175.96}]);
});
test("Stage 3: Growth", () => {
  same(growth(monthlyRevenue(parseCsv(SALES_CSV).rows)).map((m) => m.change), [null, 12.8, 14.3]);
});
test("Stage 3: A fall is negative", () => {
  same(growth([{ month: 'a', total: 200 }, { month: 'b', total: 150 }])[1].change, -25);
});
