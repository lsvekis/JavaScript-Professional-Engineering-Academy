const items = new Map([[1, { id: 1, name: "Desk lamp", price: 34.5 }]]);
let nextId = 2;
const send = (res, s, d) => { res.statusCode = s; if (d === undefined) return res.end(); res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(d)); };
function validate(b, partial) {
  const errors = [];
  if (!partial || "name" in b) if (typeof b.name !== "string" || !b.name.trim()) errors.push("name is required");
  if (!partial || "price" in b) if (typeof b.price !== "number" || b.price <= 0) errors.push("price must be a positive number");
  return errors;
}
const server = academy.createServer(async (req, res) => {
  const m = new URL(req.url, "http://x").pathname.match(/^\/products(?:\/(\d+))?$/);
  if (!m) return send(res, 404, { error: "Not found" });
  const id = m[1] && Number(m[1]);
  const body = ["POST", "PATCH"].includes(req.method) ? await req.json() : null;
  if (!id && req.method === "GET") return send(res, 200, [...items.values()]);
  if (!id && req.method === "POST") { const e = validate(body); if (e.length) return send(res, 400, { errors: e }); const p = { id: nextId++, name: body.name, price: body.price }; items.set(p.id, p); return send(res, 201, p); }
  if (!items.has(id)) return send(res, 404, { error: "Not found" });
  if (req.method === "GET") return send(res, 200, items.get(id));
  if (req.method === "PATCH") { const e = validate(body, true); if (e.length) return send(res, 400, { errors: e }); Object.assign(items.get(id), body); return send(res, 200, items.get(id)); }
  if (req.method === "DELETE") { items.delete(id); return send(res, 204); }
  send(res, 405, { error: "Method not allowed" });
});
(async () => {
  const calls = [["POST", "/products", { name: "Notebook", price: 4.25 }], ["POST", "/products", { name: "", price: -1 }], ["PATCH", "/products/1", { price: 29.99 }], ["DELETE", "/products/2"], ["GET", "/products/2"], ["GET", "/products"]];
  for (const [m, u, b] of calls) { const r = await server.request(m, u, b ? { body: b } : {}); console.log(m, u, r.status, r.body); }
})();
