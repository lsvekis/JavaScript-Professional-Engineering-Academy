const products = [{ id: 1, name: "Desk lamp", price: 34.5 }, { id: 2, name: "Notebook", price: 4.25 }];
const server = academy.createServer((req, res) => {
  res.statusCode = 200;
  res.setHeader("Content-Type", "application/json");
  res.end(JSON.stringify({ count: products.length, products }));
});
server.request("GET", "/products").then((r) => {
  console.log(r.status, r.headers["content-type"]);
  console.log(r.json().count, r.json().products[0].name);
});
