// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/api.js")));
const { ROUTES, SEED, createStore, handle, matchPath, matchRoute, reply, validateProduct } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Matching paths", () => {
  same([matchPath('/products/:id', '/products/7'), matchPath('/products/:id', '/products'), matchPath('/products', '/users'), matchPath('/a/:x', '/a/b%20c')], [{"id": "7"}, null, null, {"x": "b c"}]);
});
test("Stage 1: 404 and 405", () => {
  same([matchRoute(ROUTES, 'GET', '/products/3'), matchRoute(ROUTES, 'PUT', '/products/3'), matchRoute(ROUTES, 'GET', '/orders')], [{"status": 200, "name": "read", "params": {"id": "3"}}, {"status": 405, "allow": "GET, PATCH, DELETE"}, {"status": 404}]);
});
test("Stage 2: Validation names every bad field", () => {
  same([validateProduct({ name: ' Mug ', price: 8, stock: 5 }), validateProduct({ name: '', price: -1, stock: 1.5 }).errors, validateProduct({ price: 3 }, { partial: true }), validateProduct([1]).ok], [{"ok": true, "value": {"name": "Mug", "price": 8, "stock": 5, "category": "other"}}, {"name": "Name is required (1–60 characters).", "price": "Price must be a number of at least 0.", "stock": "Stock must be a whole number of at least 0."}, {"ok": true, "value": {"price": 3}}, false]);
});
test("Stage 2: The store", () => {
  same((() => { const s = createStore(SEED); const a = s.create({ name: 'Mug' }); s.update(2, { price: 5 }); const page = s.list({ limit: 2, page: 2 }); const removed = [s.remove(1), s.remove(1)]; const copy = s.get(2); copy.price = 0; return [a.id, s.get(2).price, page.items.map((p) => p.id), page.total, removed, s.list({ category: 'office' }).total, SEED[1].price]; })(), [4, 5, [3, 4], 4, [true, false], 1, 4.5]);
});
test("Stage 3: Creating and reading", () => {
  same((() => { const s = createStore(SEED); const c = handle({ method: 'POST', url: '/products', body: '{"name":"Mug","price":8,"stock":5}' }, s); const r = handle({ method: 'GET', url: '/products/4' }, s); return [c.status, c.headers.Location, r.body.name, handle({ method: 'GET', url: '/products/99' }, s).status]; })(), [201, "/products/4", "Mug", 404]);
});
test("Stage 3: Errors: 400, 405, 422", () => {
  same((() => { const s = createStore(SEED); const bad = handle({ method: 'POST', url: '/products', body: '{oops' }, s); const put = handle({ method: 'PUT', url: '/products/1' }, s); const inv = handle({ method: 'PATCH', url: '/products/2', body: '{"price":-1}' }, s); return [bad.status, put.status, put.headers.Allow, inv.status, inv.body.fields]; })(), [400, 405, "GET, PATCH, DELETE", 422, {"price": "Price must be a number of at least 0."}]);
});
test("Stage 3: Lists, pages and deletes", () => {
  same((() => { const s = createStore(SEED); const p = handle({ method: 'GET', url: '/products?limit=2&page=2' }, s); const d = handle({ method: 'DELETE', url: '/products/3' }, s); return [p.body.map((x) => x.id), p.headers['X-Total-Count'], d.status, d.body === undefined, handle({ method: 'DELETE', url: '/products/3' }, s).status, handle({ method: 'GET', url: '/products?limit=0' }, s).status, handle({ method: 'GET', url: '/health/' }, s).body]; })(), [[3], "3", 204, true, 404, 400, {"status": "ok"}]);
});
