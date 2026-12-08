function createNotesServer() {
  const notes = [];
  let nextId = 1;
  const send = (res, status, data) => { res.statusCode = status; res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(data)); };
  return academy.createServer(async (req, res) => {
    const { pathname } = new URL(req.url, "http://localhost");
    if (pathname === "/notes" && req.method === "GET") return send(res, 200, notes);
    if (pathname === "/notes" && req.method === "POST") {
      let body;
      try { body = JSON.parse(await req.text()); } catch { return send(res, 400, { error: "Invalid JSON" }); }
      const text = typeof body?.text === "string" ? body.text.trim() : "";
      if (!text) return send(res, 400, { error: "text is required" });
      if (text.length > 200) return send(res, 400, { error: "text is too long" });
      const note = { id: nextId++, text };
      notes.push(note);
      return send(res, 201, note);
    }
    const match = pathname.match(/^\/notes\/(\d+)$/);
    if (match && req.method === "GET") {
      const note = notes.find((n) => n.id === Number(match[1]));
      return note ? send(res, 200, note) : send(res, 404, { error: "Not found" });
    }
    send(res, 404, { error: "Not found" });
  });
}
const server = createNotesServer();
(async () => {
  const show = async (m, u, body) => { const r = await server.request(m, u, body === undefined ? {} : { body }); console.log(m, u, r.status, r.body); };
  await show("POST", "/notes", { text: "  Buy milk " });
  await show("POST", "/notes", { text: "" });
  await show("GET", "/notes");
  await show("GET", "/notes/1");
  await show("GET", "/notes/7");
})().catch((e) => console.log(e.message));
