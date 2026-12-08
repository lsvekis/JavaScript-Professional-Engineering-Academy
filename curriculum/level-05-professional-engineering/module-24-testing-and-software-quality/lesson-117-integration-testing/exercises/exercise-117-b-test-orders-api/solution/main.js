const { assert } = academy;
function buildApp() {
  const orders = [];
  return academy.createServer(async (req, res) => {
    const send = (s, d) => { res.statusCode = s; res.end(JSON.stringify(d)); };
    if (req.method === "POST" && req.url === "/orders") {
      const { item, qty } = await req.json();
      if (!item || !Number.isInteger(qty) || qty < 1) return send(400, { error: "item and a positive whole qty are required" });
      const order = { id: orders.length + 1, item, qty };
      orders.push(order); return send(201, order);
    }
    if (req.method === "GET" && req.url === "/orders") return send(200, orders);
    send(404, { error: "Not found" });
  });
}
const t = academy.tests();
t.test("creates an order", async () => {
  const r = await buildApp().request("POST", "/orders", { body: { item: "pen", qty: 2 } });
  assert.equal(r.status, 201);
  assert.deepEqual(r.json(), { id: 1, item: "pen", qty: 2 });
});
t.test("rejects a zero quantity", async () => {
  const r = await buildApp().request("POST", "/orders", { body: { item: "pen", qty: 0 } });
  assert.equal(r.status, 400);
});
t.test("lists created orders", async () => {
  const app = buildApp();
  await app.request("POST", "/orders", { body: { item: "pen", qty: 1 } });
  await app.request("POST", "/orders", { body: { item: "ink", qty: 3 } });
  assert.equal((await app.request("GET", "/orders")).json().length, 2);
});
t.run();
