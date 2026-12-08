// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/shop.js")));
const { COUNTED, FLOW, FREE_SHIPPING_FROM, ORDERS, PRODUCTS, PROMOS, SHIPPING, TAX_RATE, lowStock, makePromos, priceOrder, reserveStock, restock, salesReport, transition } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Low stock and restocking", () => {
  same((() => { let err = ''; try { restock(PRODUCTS, 'MUG', 1.5); } catch (e) { err = e.message; } const r = restock(PRODUCTS, 'MUG', 10); return [lowStock(PRODUCTS), lowStock(r).map((p) => p.sku), PRODUCTS[2].stock, err]; })(), [[{"sku": "MUG", "name": "Camping mug", "stock": 4}, {"sku": "POT", "name": "Plant pot", "stock": 3}], ["POT"], 4, "Restock with a whole number above 0."]);
});
test("Stage 1: Reserving stock is all or nothing", () => {
  same((() => { const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; const r = reserveStock(PRODUCTS, [{ sku: 'LAMP', qty: 1 }, { sku: 'NOTE', qty: 2 }, { sku: 'NOTE', qty: 1 }]); return [r.map((p) => p.stock), reserveStock(r, [{ sku: 'LAMP', qty: 1 }], -1)[0].stock, msg(() => reserveStock(PRODUCTS, [{ sku: 'LAMP', qty: 1 }, { sku: 'MUG', qty: 6 }])), msg(() => reserveStock(PRODUCTS, [{ sku: 'HAT', qty: 1 }])), PRODUCTS[0].stock]; })(), [[11, 37, 4, 25, 3], 12, "Only 4 left of Camping mug.", "Unknown product HAT.", 12]);
});
test("Stage 2: Promotion strategies", () => {
  same((() => { const p = makePromos(); const lines = [{ qty: 10, total: 3250 }, { qty: 5, total: 2250 }, { qty: 1, total: 999 }]; return [Object.keys(p), p.NONE.discount(lines), p.SAVE10.discount(lines), p.BULK.discount(lines), p.SHIPFREE.freeShipping]; })(), [["NONE", "SAVE10", "BULK", "SHIPFREE"], 0, 650, 826, true]);
});
test("Stage 2: Pricing orders", () => {
  same((() => { const short = (o) => { const p = priceOrder(o, PRODUCTS); return [p.subtotal, p.discount, p.shipping, p.tax, p.total]; }; let err = ''; try { priceOrder({ ...ORDERS[0], promo: 'FREE' }, PRODUCTS); } catch (e) { err = e.message; } return [...ORDERS.map(short), priceOrder(ORDERS[0], PRODUCTS).lines[1], err]; })(), [[3399, 0, 599, 442, 4440], [5500, 826, 599, 608, 5881], [3000, 300, 599, 351, 3650], [5850, 0, 0, 761, 6611], [4998, 0, 0, 650, 5648], {"sku": "NOTE", "name": "Notebook", "qty": 2, "unit": 450, "total": 900}, "Unknown promo code \"FREE\"."]);
});
test("Stage 3: Order transitions move stock", () => {
  same((() => { const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; const paid = transition(ORDERS[0], 'paid', PRODUCTS); const refunded = transition(paid.order, 'refunded', paid.products); return [paid.order.status, paid.products.map((p) => p.stock), refunded.products.map((p) => p.stock), transition(ORDERS[0], 'cancelled', PRODUCTS).products === PRODUCTS, msg(() => transition(ORDERS[0], 'shipped', PRODUCTS)), msg(() => transition(ORDERS[3], 'paid', PRODUCTS)), ORDERS[0].status]; })(), ["paid", [11, 38, 4, 25, 3], [12, 40, 4, 25, 3], true, "Cannot change an order from pending to shipped.", "Only 4 left of Camping mug.", "pending"]);
});
test("Stage 3: Sales report", () => {
  same([salesReport(ORDERS, PRODUCTS), salesReport([], PRODUCTS)], [{"revenue": 15179, "count": 3, "average": 5060, "bestSeller": {"sku": "PENS", "name": "Gel pens", "qty": 10}, "byStatus": {"pending": 2, "paid": 1, "shipped": 1, "delivered": 1}}, {"revenue": 0, "count": 0, "average": 0, "bestSeller": null, "byStatus": {}}]);
});
