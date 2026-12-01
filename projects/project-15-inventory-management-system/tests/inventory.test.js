// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/inventory.js")));
const { ITEMS, adjustStock, findItem, lowStock, parseDelta, receiveShipment, reorderList, stockValue } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Find by SKU, ignoring capitals", () => {
  same([findItem(ITEMS, 'mug-01').name, findItem(ITEMS, 'XYZ') === undefined], ["Ceramic mug", true]);
});
test("Stage 1: A sale reduces stock in a new snapshot", () => {
  same((() => { const r = adjustStock(ITEMS, 'MUG-01', -3); return [r.ok, findItem(r.items, 'MUG-01').qty, ITEMS[2].qty, r.items === ITEMS]; })(), [true, 12, 15, false]);
});
test("Stage 1: Unchanged items are reused, the changed one is new", () => {
  same((() => { const r = adjustStock(ITEMS, 'MUG-01', -3); return [r.items[0] === ITEMS[0], r.items[2] === ITEMS[2]]; })(), [true, false]);
});
test("Stage 1: Refusals", () => {
  same([adjustStock(ITEMS, 'POT-01', -5).error, adjustStock(ITEMS, 'NOPE', 1).error, adjustStock(ITEMS, 'POT-01', -2).ok], ["Only 2 in stock.", "Unknown SKU.", true]);
});
test("Stage 2: Stock value", () => {
  same(stockValue(ITEMS), 352);
});
test("Stage 2: Low stock includes the reorder level itself", () => {
  same([lowStock(ITEMS).map((i) => i.sku), lowStock([{ qty: 5, reorderLevel: 5 }]).length], [["TEA-02", "POT-01"], 1]);
});
test("Stage 2: Reorder list", () => {
  same(reorderList(ITEMS), [{"sku": "TEA-02", "name": "Black tea (100 g)", "order": 30}, {"sku": "POT-01", "name": "Glass teapot", "order": 6}]);
});
test("Stage 3: Receiving a shipment", () => {
  same((() => { const r = receiveShipment(ITEMS, [{ sku: 'TEA-02', qty: 30 }, { sku: 'POT-01', qty: 6 }]); return [r.ok, reorderList(r.items).length, findItem(r.items, 'TEA-02').qty]; })(), [true, 0, 38]);
});
test("Stage 3: A bad line cancels the whole shipment", () => {
  same([receiveShipment(ITEMS, [{ sku: 'TEA-02', qty: 30 }, { sku: 'BAD', qty: 1 }]).error, receiveShipment(ITEMS, [{ sku: 'TEA-02', qty: 0 }]).error], ["BAD: Unknown SKU.", "Quantities must be greater than 0."]);
});
test("Stage 3: Parsing the change", () => {
  same([parseDelta('-3'), parseDelta('0').ok, parseDelta('1.5').ok, parseDelta('').ok], [{"ok": true, "value": -3}, false, false, false]);
});
