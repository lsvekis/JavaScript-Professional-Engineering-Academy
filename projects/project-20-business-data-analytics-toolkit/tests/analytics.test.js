// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/analytics.js")));
const { CUSTOMERS, ORDERS, averageOrderValue, createFilter, customerStats, enrichOrders, kpis, orderTotal, repeatRate, revenueBy, topProducts, validateRange } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Order totals", () => {
  same(ORDERS.map(orderTotal), [140, 70, 144, 120, 85, 105, 136, 25]);
});
test("Stage 1: Join with customers", () => {
  same((() => { const e = enrichOrders(ORDERS, CUSTOMERS); return [e[0].customer, e[0].country, e[0].total, e[7].customer, e[7].country]; })(), ["Aurora Cafe", "CA", 140, "Unknown", "?"]);
});
test("Stage 1: Joining does not change the orders", () => {
  same((enrichOrders(ORDERS, CUSTOMERS), 'total' in ORDERS[0]), false);
});
test("Stage 2: Revenue by month", () => {
  same(revenueBy(enrichOrders(ORDERS, CUSTOMERS), (o) => o.date.slice(0, 7)), {"2026-07": 210, "2026-08": 349, "2026-09": 266});
});
test("Stage 2: Revenue by country", () => {
  same(revenueBy(enrichOrders(ORDERS, CUSTOMERS), (o) => o.country), {"CA": 540, "US": 175, "UK": 85, "?": 25});
});
test("Stage 2: Average order value", () => {
  same([averageOrderValue(enrichOrders(ORDERS, CUSTOMERS)), averageOrderValue([])], [103.13, 0]);
});
test("Stage 3: Customer ranking", () => {
  same(customerStats(enrichOrders(ORDERS, CUSTOMERS)).slice(0, 2), [{"customer": "Aurora Cafe", "orders": 3, "revenue": 420}, {"customer": "Birch Books", "orders": 2, "revenue": 175}]);
});
test("Stage 3: Product ranking", () => {
  same(topProducts(ORDERS).map((p) => p.sku + ' ' + p.revenue), ["BEAN 360", "PAPER 210", "TOWEL 120", "INK 75", "CUP 60"]);
});
test("Stage 3: Repeat-customer rate", () => {
  same([repeatRate(ORDERS), repeatRate([])], [40, 0]);
});
test("Stage 4: A date-range filter (closure)", () => {
  same(enrichOrders(ORDERS, CUSTOMERS).filter(createFilter({ from: '2026-08-01', to: '2026-08-31' })).map((o) => o.id), ["o3", "o4", "o5"]);
});
test("Stage 4: A country filter, and no filter", () => {
  same([enrichOrders(ORDERS, CUSTOMERS).filter(createFilter({ country: 'CA' })).length, enrichOrders(ORDERS, CUSTOMERS).filter(createFilter()).length], [4, 8]);
});
test("Stage 4: KPIs", () => {
  same(kpis(enrichOrders(ORDERS, CUSTOMERS)), {"orders": 8, "revenue": 825, "average": 103.13, "customers": 5});
});
test("Stage 4: Date range validation", () => {
  same([validateRange('2026-09-01', '2026-08-01'), validateRange('2026-08-01', '2026-08-01'), validateRange('', '2026-08-01')], ["The start date must be before the end date.", "", ""]);
});
