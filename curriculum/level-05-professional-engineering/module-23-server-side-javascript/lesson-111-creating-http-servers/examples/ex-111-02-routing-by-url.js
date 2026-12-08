const server = academy.createServer((req, res) => {
  const { pathname, searchParams } = new URL(req.url, "http://localhost");
  if (req.method === "GET" && pathname === "/") return res.end("Home");
  if (req.method === "GET" && pathname === "/greet") return res.end("Hello, " + (searchParams.get("name") || "guest"));
  res.statusCode = 404;
  res.end("Not found: " + pathname);
});
(async () => {
  for (const url of ["/", "/greet?name=Ada", "/greet", "/admin"]) {
    const r = await server.request("GET", url);
    console.log(r.status, r.body);
  }
})();
