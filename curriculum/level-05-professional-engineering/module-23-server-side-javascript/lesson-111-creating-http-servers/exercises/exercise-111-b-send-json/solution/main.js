function sendJson(res, status, data) {
  const body = JSON.stringify(data);
  res.statusCode = status;
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  res.setHeader("Content-Length", new TextEncoder().encode(body).length);
  res.end(body);
}
const server = academy.createServer((req, res) => sendJson(res, 200, { city: "Zürich", temp: 4 }));
server.request("GET", "/").then((r) => console.log(r.status, r.headers["content-type"], r.headers["content-length"], r.body));
