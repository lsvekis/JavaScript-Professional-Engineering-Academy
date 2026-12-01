// Run with: node --test
// Uses only Node's built-in test runner (Node 18+). No dependencies.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const cart = require(path.join(__dirname, "../solution/cart.js"));
const PRODUCTS = require(path.join(__dirname, "../sample-data/products.json"));

test("reference cart with SAVE10 totals 89.10", () => {
  const t = cart.totals([{ id: "A", quantity: 2 }, { id: "B", quantity: 1 }], PRODUCTS, "SAVE10");
  assert.deepEqual({ subtotal: t.subtotal, discount: t.discount, tax: t.tax, total: t.total }, { subtotal: 90, discount: 9, tax: 8.1, total: 89.1 });
});
test("empty cart totals are zero", () => {
  assert.equal(cart.totals([], PRODUCTS).total, 0);
});
test("addItem merges and caps at 99", () => {
  assert.deepEqual(cart.addItem([{ id: "A", quantity: 98 }], "A", 5), [{ id: "A", quantity: 99 }]);
});
test("setQuantity validates its input", () => {
  assert.throws(() => cart.setQuantity([{ id: "A", quantity: 1 }], "A", 100), RangeError);
  assert.throws(() => cart.setQuantity([{ id: "A", quantity: 1 }], "A", 1.5), RangeError);
  assert.deepEqual(cart.setQuantity([{ id: "A", quantity: 1 }], "A", 0), []);
});
test("functions never mutate their inputs", () => {
  const c = [{ id: "A", quantity: 1 }];
  const before = JSON.stringify(c);
  cart.addItem(c, "A"); cart.removeItem(c, "A"); cart.setQuantity(c, "A", 4); cart.totals(c, PRODUCTS, "SAVE10");
  assert.equal(JSON.stringify(c), before);
});
test("unknown discount codes are ignored", () => {
  assert.equal(cart.totals([{ id: "A", quantity: 1 }], PRODUCTS, "FREE").discount, 0);
});
