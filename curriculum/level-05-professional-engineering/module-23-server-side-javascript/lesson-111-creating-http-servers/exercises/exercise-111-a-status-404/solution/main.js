const products = { 1: "Desk lamp", 2: "Notebook" };
const server = academy.createServer((req, res) => {
  const id = req.url.split("/").pop();
  const name = products[id];
  res.setHeader("Content-Type", "application/json");
  if (!name) res.statusCode = 404;
  res.end(JSON.stringify(name ? { id: Number(id), name } : { error: "Product not found" }));
});
(async () => {
  for (const url of ["/products/1", "/products/9"]) {
    const r = await server.request("GET", url);
    console.log(r.status, r.body);
  }
})();
