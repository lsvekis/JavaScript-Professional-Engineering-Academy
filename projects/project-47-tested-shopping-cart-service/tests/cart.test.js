// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
// The browser loads memory-fs.js first as a script; in Node its values become globals the same way.
Object.assign(globalThis, require(path.join(__dirname, "../solution/memory-fs.js")));
const lib = Object.assign({}, require(path.join(__dirname, "../solution/memory-fs.js")), require(path.join(__dirname, "../solution/cart.js")));
const { CODES, FREE_SHIPPING_FROM, PRODUCTS, SHIPPING, TAX_RATE, createCart, createCatalog, formatCents, memoryFs, priceCode, runCli, totals } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Formatting cents", () => {
  same([formatCents(1250), formatCents(5), formatCents(0), formatCents(-499), formatCents(123456)], ["$12.50", "$0.05", "$0.00", "-$4.99", "$1234.56"]);
});
test("Stage 1: Codes", () => {
  same([priceCode('save10', 6348, '2026-03-10'), priceCode('SAVE10', 6348, '2027-01-05').error, priceCode('FIVEOFF', 1999, '2026-03-10').error, priceCode('FIVEOFF', 2000, '2026-03-10').discount, priceCode('FREESHIP', 100, '2026-03-10').freeShipping, priceCode('BOGUS', 100, '2026-03-10').error, priceCode(undefined, 100, 'x').discount], [{"ok": true, "discount": 635, "freeShipping": false}, "Code SAVE10 expired on 2026-12-31.", "FIVEOFF needs a subtotal of $20.00.", 500, true, "Unknown code: BOGUS", 0]);
});
test("Stage 1: A discount never exceeds the subtotal", () => {
  same(priceCode('X', 300, '2026-01-01', { X: { type: 'fixed', value: 500 } }).discount, 300);
});
test("Stage 2: Adding checks the catalog (with a fake)", async () => {
  same(await ((async () => { const calls = []; const fake = { async get(id) { calls.push(id); return id === 7 ? { id: 7, name: 'Mug', price: 800, stock: 3 } : null; } }; const cart = createCart({ catalog: fake }); const a = await cart.add(7, 2); const b = await cart.add(7, 2); const c = await cart.add(9, 1); const d = await cart.add(7, 0); return [a, b.error, c.error, d.error, calls, cart.subtotal()]; })()), [{"ok": true, "qty": 2}, "Only 3 Mug in stock.", "No product with id 9.", "Quantity must be a whole number from 1 to 20.", [7, 7, 9], 1600]);
});
test("Stage 2: list returns copies", async () => {
  same(await ((async () => { const cart = createCart({ catalog: createCatalog(PRODUCTS) }); await cart.add(2, 1); cart.list()[0].qty = 99; return [cart.list()[0].qty, cart.remove(2), cart.remove(2)]; })()), [1, true, false]);
});
test("Stage 3: Totals with tax and shipping", () => {
  same([totals([{ price: 2499, qty: 2 }, { price: 450, qty: 3 }], { today: '2026-03-10' }), totals([{ price: 2499, qty: 2 }, { price: 450, qty: 3 }], { code: 'SAVE10', today: '2026-03-10' }), totals([{ price: 450, qty: 2 }], { today: '2026-03-10' }).shipping], [{"ok": true, "subtotal": 6348, "discount": 0, "shipping": 0, "tax": 825, "total": 7173}, {"ok": true, "subtotal": 6348, "discount": 635, "shipping": 0, "tax": 743, "total": 6456}, 499]);
});
test("Stage 3: The command line with a fixed date", async () => {
  same(await ((async () => { const fs = memoryFs(); const run = (a) => runCli(a, { fs, today: '2027-01-05' }); await run(['add', '1', '2']); const exp = await run(['checkout', '--code', 'SAVE10']); const ok = await run(['checkout', '--code', 'SAVE10', '--date', '2026-12-31']); return [exp, ok.output.slice(-4)]; })()), [{"output": ["Code SAVE10 expired on 2026-12-31."], "code": 1}, ["Discount -$5.00", "Shipping $4.99", "Tax $5.85", "Total $55.82"]]);
});
