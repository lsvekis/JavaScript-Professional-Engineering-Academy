// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/cart.js")));
const { CODES, FREE_SHIPPING_FROM, MAX_QTY, PRODUCTS, SAMPLE_CART, SHIPPING, addToCart, applyCode, cartLines, formatMoney, removeFromCart, setQty, subtotal, totals } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Formatting money", () => {
  same([formatMoney(450), formatMoney(0), formatMoney(123456)], ["$4.50", "$0.00", "$1234.56"]);
});
test("Stage 1: Cart lines", () => {
  same(cartLines(SAMPLE_CART, PRODUCTS), [{"id": "p1", "name": "Notebook", "price": 450, "qty": 2, "total": 900}, {"id": "p4", "name": "Sticky notes", "price": 199, "qty": 1, "total": 199}]);
});
test("Stage 1: Unknown products are skipped; subtotal", () => {
  same([cartLines([{ id: 'zz', qty: 1 }], PRODUCTS), subtotal(cartLines(SAMPLE_CART, PRODUCTS))], [[], 1099]);
});
test("Stage 2: Adding products", () => {
  same([addToCart(SAMPLE_CART, 'p1')[0].qty, addToCart(SAMPLE_CART, 'p3').at(-1), addToCart([{ id: 'p1', qty: 10 }], 'p1')[0].qty, SAMPLE_CART[0].qty], [3, {"id": "p3", "qty": 1}, 10, 2]);
});
test("Stage 2: Setting quantities", () => {
  same([setQty(SAMPLE_CART, 'p1', 5)[0].qty, setQty(SAMPLE_CART, 'p1', 0).map((i) => i.id), setQty(SAMPLE_CART, 'p1', 40)[0].qty, setQty(SAMPLE_CART, 'p1', NaN) === SAMPLE_CART, setQty(SAMPLE_CART, 'p1', 2.5) === SAMPLE_CART], [5, ["p4"], 10, true, true]);
});
test("Stage 2: Removing a line", () => {
  same(removeFromCart(SAMPLE_CART, 'p4'), [{"id": "p1", "qty": 2}]);
});
test("Stage 3: Valid codes", () => {
  same([applyCode(' save10 ', 1225), applyCode('FIVEOFF', 2500)], [{"ok": true, "discount": 123, "message": "SAVE10: 10% off."}, {"ok": true, "discount": 500, "message": "FIVEOFF: $5.00 off."}]);
});
test("Stage 3: Codes that are refused", () => {
  same([applyCode('FIVEOFF', 1099), applyCode('NOPE', 100)], [{"ok": false, "discount": 0, "message": "FIVEOFF needs a subtotal of $20.00."}, {"ok": false, "discount": 0, "message": "That code is not valid."}]);
});
test("Stage 3: Shipping and totals", () => {
  same([totals(1099, 0), totals(3500, 350), totals(0, 0)], [{"subtotal": 1099, "discount": 0, "shipping": 399, "total": 1498}, {"subtotal": 3500, "discount": 350, "shipping": 0, "total": 3150}, {"subtotal": 0, "discount": 0, "shipping": 0, "total": 0}]);
});
