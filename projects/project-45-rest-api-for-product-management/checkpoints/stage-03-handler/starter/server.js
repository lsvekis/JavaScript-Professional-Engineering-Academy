#!/usr/bin/env node
// server.js · serves the handler over real HTTP (provided). Run: node server.js, then open http://localhost:3000/products
// Try: curl -X POST localhost:3000/products -H "Content-Type: application/json" -d '{"name":"Mug","price":8,"stock":5}'
const http = require("node:http");
const api = require("./api.js");
const store = api.createStore(api.SEED);
const PORT = Number(process.env.PORT) || 3000;
http
  .createServer((req, res) => {
    let body = "";
    req.on("data", (chunk) => (body += chunk));
    req.on("end", () => {
      const r = api.handle({ method: req.method, url: req.url, body: body || null }, store);
      res.writeHead(r.status, { ...(r.body === undefined ? {} : { "Content-Type": "application/json" }), ...r.headers });
      res.end(r.body === undefined ? undefined : JSON.stringify(r.body));
    });
  })
  .listen(PORT, () => console.log("API listening on http://localhost:" + PORT));
