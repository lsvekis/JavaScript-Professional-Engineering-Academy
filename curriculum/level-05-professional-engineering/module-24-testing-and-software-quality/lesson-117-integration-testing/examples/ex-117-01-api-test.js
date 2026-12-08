const { assert } = academy;
async function buildApp(db) {
  await db.exec("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE)");
  return academy.createServer(async (req, res) => {
    const send = (s, d) => { res.statusCode = s; res.end(JSON.stringify(d)); };
    if (req.method === "POST" && req.url === "/items") {
      const { name } = await req.json();
      if (!name) return send(400, { error: "name required" });
      try { const r = await db.run("INSERT INTO items (name) VALUES (?)", [name]); return send(201, { id: r.lastID, name }); }
      catch { return send(409, { error: "duplicate" }); }
    }
    if (req.method === "GET" && req.url === "/items") return send(200, await db.all("SELECT * FROM items ORDER BY id"));
    send(404, { error: "not found" });
  });
}
const t = academy.tests();
let app;
t.beforeEach(async () => { app = await buildApp(academy.db()); });
t.test("creates and lists an item", async () => {
  const created = await app.request("POST", "/items", { body: { name: "lamp" } });
  assert.equal(created.status, 201);
  assert.deepEqual((await app.request("GET", "/items")).json(), [{ id: 1, name: "lamp" }]);
});
t.test("rejects duplicates with 409", async () => {
  await app.request("POST", "/items", { body: { name: "lamp" } });
  assert.equal((await app.request("POST", "/items", { body: { name: "lamp" } })).status, 409);
});
t.test("starts with an empty list", async () => assert.deepEqual((await app.request("GET", "/items")).json(), []));
t.run();
