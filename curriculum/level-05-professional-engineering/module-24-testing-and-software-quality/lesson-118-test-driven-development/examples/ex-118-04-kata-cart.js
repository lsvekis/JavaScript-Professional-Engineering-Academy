const { assert } = academy;
const t = academy.tests();
function createCart() {
  const lines = new Map();
  return {
    add(sku, price, qty = 1) { const l = lines.get(sku) || { price, qty: 0 }; l.qty += qty; lines.set(sku, l); },
    remove(sku) { lines.delete(sku); },
    count: () => [...lines.values()].reduce((n, l) => n + l.qty, 0),
    totalCents: () => [...lines.values()].reduce((s, l) => s + l.price * l.qty, 0)
  };
}
let cart;
t.beforeEach(() => { cart = createCart(); });
t.describe("cart", () => {
  t.test("starts empty", () => { assert.equal(cart.count(), 0); assert.equal(cart.totalCents(), 0); });
  t.test("adds quantities of the same item", () => { cart.add("pen", 150); cart.add("pen", 150, 2); assert.equal(cart.count(), 3); });
  t.test("totals in cents", () => { cart.add("pen", 150, 2); cart.add("ink", 899); assert.equal(cart.totalCents(), 1199); });
  t.test("removes an item", () => { cart.add("pen", 150); cart.remove("pen"); assert.equal(cart.count(), 0); });
});
t.run();
