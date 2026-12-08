async function readJson(req, limit = 1000) {
  let text = "";
  for await (const chunk of req) {
    text += chunk;
    if (text.length > limit) throw Object.assign(new Error("Body too large"), { status: 413 });
  }
  try { return JSON.parse(text); } catch { throw Object.assign(new Error("Invalid JSON"), { status: 400 }); }
}
const server = academy.createServer(async (req, res) => {
  res.setHeader("Content-Type", "application/json");
  try {
    const body = await readJson(req);
    res.statusCode = 201;
    res.end(JSON.stringify({ received: body.name }));
  } catch (e) {
    res.statusCode = e.status || 500;
    res.end(JSON.stringify({ error: e.message }));
  }
});
(async () => {
  for (const body of ['{"name":"Lamp"}', '{name: Lamp}', "x".repeat(2000)]) {
    const r = await server.request("POST", "/items", { body, headers: { "Content-Type": "application/json" } });
    console.log(r.status, r.body);
  }
})();
