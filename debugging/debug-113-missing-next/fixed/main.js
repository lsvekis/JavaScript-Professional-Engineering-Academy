const middleware = [
  (req, res, next) => { console.log("log " + req.method + " " + req.url); next(); },
  (req, res) => { res.statusCode = 200; res.end(JSON.stringify(["lamp"])); }
];
const server = academy.createServer((req, res) => {
  const go = (i) => middleware[i] && middleware[i](req, res, () => go(i + 1));
  go(0);
});
server.request("GET", "/products").then((r) => console.log(r.status, r.body));
