let dbUp = true;
const checks = { database: async () => dbUp, cache: async () => true };
const server = academy.createServer(async (req, res) => {
  if (req.url !== "/health") { res.statusCode = 404; return res.end(); }
  const results = {};
  for (const [name, check] of Object.entries(checks)) results[name] = (await check()) ? "ok" : "down";
  const healthy = Object.values(results).every((v) => v === "ok");
  res.statusCode = healthy ? 200 : 503;
  res.setHeader("Content-Type", "application/json");
  res.end(JSON.stringify({ status: healthy ? "ok" : "degraded", version: "1.4.2", checks: results }));
});
(async () => {
  let r = await server.request("GET", "/health");
  console.log(r.status, r.body);
  dbUp = false;
  r = await server.request("GET", "/health");
  console.log(r.status, r.body);
})();
