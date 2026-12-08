const fs = academy.fs({ "public/index.html": "<h1>Shop</h1>", "public/app.css": "h1{color:teal}", "secret.txt": "do not serve" });
const path = academy.path;
const types = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".json": "application/json" };
const server = academy.createServer(async (req, res) => {
  const pathname = decodeURIComponent(new URL(req.url, "http://localhost").pathname);
  const file = path.join("public", pathname === "/" ? "index.html" : pathname);
  if (!file.startsWith("public/")) { res.statusCode = 403; return res.end("Forbidden"); }
  try {
    const body = await fs.readFile(file, "utf8");
    res.setHeader("Content-Type", types[path.extname(file)] || "application/octet-stream");
    res.end(body);
  } catch { res.statusCode = 404; res.end("Not found"); }
});
(async () => {
  for (const url of ["/", "/app.css", "/missing.js", "/..%2Fsecret.txt"]) {
    const r = await server.request("GET", url);
    console.log(r.status, r.headers["content-type"] || "-", r.body);
  }
})();
