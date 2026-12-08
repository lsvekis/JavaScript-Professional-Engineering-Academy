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
// Write three tests with these names, each using a NEW app from buildApp():
//   "creates an order"            POST {item:"pen", qty:2} -> 201 and body {id:1,item:"pen",qty:2}
//   "rejects a zero quantity"     POST {item:"pen", qty:0} -> 400
//   "lists created orders"        two POSTs, then GET /orders has length 2
t.run();
