#!/usr/bin/env node
// server.js · serves the API and the client over HTTP (provided). Run: node server.js, then open http://localhost:3000
// The client (index.html + app.js) detects that it was served over HTTP and calls the API with fetch().
const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");
const { createApp, createProjectStore, SEED } = require("./api.js");
const app = createApp({ store: createProjectStore(SEED) });
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css" };
const PORT = Number(process.env.PORT) || 3000;
http
  .createServer((req, res) => {
    let body = "";
    req.on("data", (chunk) => (body += chunk));
    req.on("end", () => {
      if (req.url.startsWith("/api/")) {
        const r = app.handle({ method: req.method, url: req.url, headers: req.headers, body: body || null });
        res.writeHead(r.status, { ...(r.body === undefined ? {} : { "Content-Type": "application/json" }), ...r.headers });
        return res.end(r.body === undefined ? undefined : JSON.stringify(r.body));
      }
      // Static files from this folder only (basename stops ../ tricks).
      const file = req.url === "/" ? "index.html" : path.basename(req.url.split("?")[0]);
      fs.readFile(path.join(__dirname, file), (err, data) => {
        if (err) {
          res.writeHead(404, { "Content-Type": "text/plain" });
          return res.end("Not found");
        }
        res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
        res.end(data);
      });
    });
  })
  .listen(PORT, () => console.log("Project Tracker on http://localhost:" + PORT));
