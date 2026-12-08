async function createApi(db) {
  await db.exec("CREATE TABLE contacts (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)");
  const send = (res, s, d) => { res.statusCode = s; res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(d)); };
  return academy.createServer(async (req, res) => {
    const url = new URL(req.url, "http://x");
    if (url.pathname === "/contacts" && req.method === "POST") {
      const { name, email } = await req.json();
      if (!name || typeof email !== "string" || !email.includes("@")) return send(res, 400, { error: "name and a valid email are required" });
      try {
        const { lastID } = await db.run("INSERT INTO contacts (name, email) VALUES (?, ?)", [name, email]);
        return send(res, 201, await db.get("SELECT id, name, email FROM contacts WHERE id = ?", [lastID]));
      } catch (e) {
        if (/UNIQUE/.test(e.message)) return send(res, 409, { error: "Email already exists" });
        throw e;
      }
    }
    if (url.pathname === "/contacts" && req.method === "GET") {
      return send(res, 200, await db.all("SELECT id, name, email FROM contacts WHERE name LIKE ? ORDER BY name", ["%" + (url.searchParams.get("q") || "") + "%"]));
    }
    const m = url.pathname.match(/^\/contacts\/(\d+)$/);
    if (m && req.method === "GET") {
      const row = await db.get("SELECT id, name, email FROM contacts WHERE id = ?", [Number(m[1])]);
      return row ? send(res, 200, row) : send(res, 404, { error: "Not found" });
    }
    send(res, 404, { error: "Not found" });
  });
}
(async () => {
  const server = await createApi(academy.db());
  const send = async (m, u, body) => { const r = await server.request(m, u, body ? { body } : {}); console.log(m, u, r.status, r.body); };
  await send("POST", "/contacts", { name: "Ada Lovelace", email: "ada@example.com" });
  await send("POST", "/contacts", { name: "Alan Turing", email: "alan@example.com" });
  await send("POST", "/contacts", { name: "Ada Clone", email: "ada@example.com" });
  await send("POST", "/contacts", { name: "", email: "x" });
  await send("GET", "/contacts?q=ADA");
  await send("GET", "/contacts/5");
})().catch((e) => console.log(e.message));
