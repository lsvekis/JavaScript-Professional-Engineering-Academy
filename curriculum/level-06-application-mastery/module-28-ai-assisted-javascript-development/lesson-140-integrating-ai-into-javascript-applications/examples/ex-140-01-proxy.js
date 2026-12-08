const SECRET = { AI_KEY: "demo-ai-key" };          // in real apps: process.env on the server, never in the browser
const server = academy.createServer(async (req, res) => {
  if (req.method !== "POST" || req.url !== "/api/summary") { res.statusCode = 404; return res.end("Not found"); }
  let text;
  try { ({ text } = await req.json()); } catch { text = undefined; }
  if (typeof text !== "string" || !text.trim() || text.length > 2000) { res.statusCode = 400; return res.end(JSON.stringify({ error: "text is required (max 2000 characters)" })); }
  const ai = await fetch("https://api.example.com/ai/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer " + SECRET.AI_KEY },
    body: JSON.stringify({ messages: [{ role: "user", content: "summarize: " + text }] })
  });
  const data = await ai.json();
  res.setHeader("Content-Type", "application/json");
  res.end(JSON.stringify({ summary: data.reply }));
});
(async () => {
  const ok = await server.request("POST", "/api/summary", { body: JSON.stringify({ text: "Ticket 512: the yoga class was double-booked. Two members arrived for one mat." }) });
  console.log(ok.status, ok.body);
  const bad = await server.request("POST", "/api/summary", { body: JSON.stringify({ text: "" }) });
  console.log(bad.status, bad.body);
})();
