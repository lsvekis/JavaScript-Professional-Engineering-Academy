const { assert } = academy;
let seq = 0;
function makeOrder(overrides = {}) {
  seq++;
  return { id: "ord-" + seq, status: "paid", items: [{ sku: "pen", qty: 1, priceCents: 150 }], customer: { name: "Test Customer", country: "CA" }, ...overrides };
}
function canShip(order) {
  if (order.status !== "paid") return "not paid";
  if (!order.items.length) return "no items";
  if (!["CA", "US"].includes(order.customer.country)) return "no shipping to " + order.customer.country;
  return "ok";
}
const t = academy.tests();
t.test("a normal order can ship", () => assert.equal(canShip(makeOrder()), "ok"));
t.test("unpaid orders wait", () => assert.equal(canShip(makeOrder({ status: "pending" })), "not paid"));
t.test("empty orders cannot ship", () => assert.equal(canShip(makeOrder({ items: [] })), "no items"));
t.test("unsupported countries", () => assert.equal(canShip(makeOrder({ customer: { name: "X", country: "FR" } })), "no shipping to FR"));
t.run().then(() => console.log("last id:", makeOrder().id));
