// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/catalogue.js")));
const { PRODUCTS, applyFilters, byCategory, categoryCounts, inStock, priceStats, searchByName, sortProducts, upToPrice } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: By category; all keeps everything", () => {
  same([byCategory(PRODUCTS, 'office').map((p) => p.id), byCategory(PRODUCTS, 'all').length], [["p6", "p7"], 8]);
});
test("Stage 1: Up to a price, including the limit", () => {
  same(upToPrice(PRODUCTS, 18).map((p) => p.id), ["p5", "p6", "p8"]);
});
test("Stage 1: No price limit", () => {
  same([upToPrice(PRODUCTS, null).length, upToPrice(PRODUCTS, undefined).length, upToPrice(PRODUCTS, 0).length], [8, 8, 0]);
});
test("Stage 1: In stock", () => {
  same(inStock(PRODUCTS).map((p) => p.id), ["p1", "p3", "p4", "p5", "p6", "p7"]);
});
test("Stage 2: Search by name", () => {
  same([searchByName(PRODUCTS, 'LAMP').map((p) => p.id), searchByName(PRODUCTS, '').length], [["p3"], 8]);
});
test("Stage 2: Sort by price both ways", () => {
  same([sortProducts(PRODUCTS, 'price-asc')[0].id, sortProducts(PRODUCTS, 'price-desc')[0].id], ["p6", "p7"]);
});
test("Stage 2: Sort by rating and name", () => {
  same([sortProducts(PRODUCTS, 'rating')[0].name, sortProducts(PRODUCTS, 'name')[0].name], ["Wool Blanket", "Camping Stove"]);
});
test("Stage 2: Sorting does not change the data", () => {
  same((sortProducts(PRODUCTS, 'price-desc'), PRODUCTS[0].id), "p1");
});
test("Stage 3: The full pipeline", () => {
  same(applyFilters(PRODUCTS, { category: 'outdoor', maxPrice: 50, inStockOnly: true }).map((p) => p.name), ["Water Bottle"]);
});
test("Stage 3: Defaults when options are missing", () => {
  same([applyFilters(PRODUCTS).length, applyFilters(PRODUCTS, { query: 'e', sort: 'price-asc' }).map((p) => p.id)], [8, ["p6", "p5", "p3", "p2", "p4", "p7"]]);
});
test("Stage 3: Category counts", () => {
  same(categoryCounts(PRODUCTS), {"outdoor": 3, "home": 3, "office": 2});
});
test("Stage 3: Price statistics", () => {
  same(priceStats(PRODUCTS), {"count": 8, "min": 12, "max": 249, "average": 64.88});
});
test("Stage 3: Statistics for nothing", () => {
  same(priceStats([]), {"count": 0, "min": 0, "max": 0, "average": 0});
});
