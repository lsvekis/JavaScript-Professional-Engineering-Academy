"""Module 23 · Server-Side JavaScript (Lessons 111–115)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

SERVER_NOTE = "The code runner is a browser, so these lessons use `academy.createServer(handler)`, a stand-in for Node's `http.createServer`. The handler receives the same kind of `req` and `res` objects, and `server.request(method, url, { headers, body })` plays the part of a client such as fetch or curl. `academy.db()` is a small in-memory SQL database with the same async style as SQLite drivers."

# ------------------------------------------------------------------ Lesson 111
L111 = {
 "number": 111,
 "openingQuestion": "Every web page and API you have fetched was answered by a server. What does a server actually do between receiving a request and sending the response?",
 "objective": "Create HTTP servers in Node: read the method, URL, headers and body of a request, and send responses with status codes, headers and JSON.",
 "prerequisites": ["lesson-110", "lesson-081"], "estimatedMinutes": 55, "skills": ["server-side", "http"],
 "starter": {"code": "// In Node.js: import http from \"node:http\"; const server = http.createServer(handler); server.listen(3000);\nconst server = academy.createServer((req, res) => {\n  res.setHeader(\"Content-Type\", \"text/plain\");\n  res.end(\"Hello from \" + req.method + \" \" + req.url);\n});\nserver.listen(3000, () => console.log(\"listening on http://localhost:3000\"));\nserver.request(\"GET\", \"/hello\").then((r) => console.log(r.status, r.body));\n",
  "note": SERVER_NOTE},
 "beginner": [
  "A **server** is a program that waits for **requests** and sends **responses**. In Node, `http.createServer(handler)` creates one, and `server.listen(3000)` starts it on port 3000.",
  "The handler gets `req` (the request: `req.method`, `req.url`, `req.headers`) and `res` (the response you build).",
  "Set the status with `res.statusCode = 404` (200 is the default), add headers with `res.setHeader(\"Content-Type\", \"application/json\")`, and finish with `res.end(body)`.",
  "Every request must end with exactly one `res.end()`. If you forget it, the client waits until it times out."
 ],
 "professional": [
  "Parse the URL with `new URL(req.url, \"http://localhost\")` to get the pathname and query parameters safely.",
  "Request bodies arrive in chunks: collect them (`for await (const chunk of req)`), enforce a size limit, then parse JSON inside try/catch and answer 400 for invalid input.",
  "Use the right status family: 2xx success, 3xx redirects, 4xx client mistakes (400 invalid, 401 not signed in, 403 forbidden, 404 not found), 5xx server faults. Never leak stack traces in 500 responses.",
  "Real projects usually use a framework (Express, Fastify, Hono) on top of node:http, but the request/response model underneath is exactly this."
 ],
 "definitions": [
  {"term": "HTTP server", "definition": "A program that listens on a port and answers HTTP requests."},
  {"term": "Request handler", "definition": "The function called for every request with req and res objects."},
  {"term": "Status code", "definition": "The three-digit number that summarises the result of a request."},
  {"term": "Content-Type", "definition": "The header that tells the client what format the body is in."},
  {"term": "Port", "definition": "A number that identifies which program on a machine receives network traffic."}
 ],
 "visual": {"object": "object-086", "title": "Request-response lifecycle", "caption": "Follow one request from the client through the handler to the response and back."},
 "examples": [
  EX("json-response", "Sending JSON", "Set the status and Content-Type, then end with a JSON string.", """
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
   """, ["200 application/json", "2 Desk lamp"], ["Sending an object to res.end, which expects a string or bytes."], "Add a Cache-Control: no-store header.", ["createServer", "JSON responses"], "HTTP", "shop API"),
  EX("routing-by-url", "Different answers for different URLs", "Check method and pathname, and answer 404 for anything else.", """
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
   """, ["200 Home", "200 Hello, Ada", "200 Hello, guest", "404 Not found: /admin"], ["Comparing req.url to \"/greet\" directly, which fails as soon as a query string is added."], "Answer 405 Method Not Allowed for POST /.", ["URL parsing", "404"], "HTTP", "website", difficulty="intermediate"),
  EX("read-body", "Reading a JSON body", "Collect the body chunks, parse JSON safely and answer 400 when it is invalid.", """
    async function readJson(req, limit = 1000) {
      let text = "";
      for await (const chunk of req) {
        text += chunk;
        if (text.length > limit) throw Object.assign(new Error("Body too large"), { status: 413 });
      }
      try { return JSON.parse(text); } catch { throw Object.assign(new Error("Invalid JSON"), { status: 400 }); }
    }
    const server = academy.createServer(async (req, res) => {
      res.setHeader("Content-Type", "application/json");
      try {
        const body = await readJson(req);
        res.statusCode = 201;
        res.end(JSON.stringify({ received: body.name }));
      } catch (e) {
        res.statusCode = e.status || 500;
        res.end(JSON.stringify({ error: e.message }));
      }
    });
    (async () => {
      for (const body of ['{"name":"Lamp"}', '{name: Lamp}', "x".repeat(2000)]) {
        const r = await server.request("POST", "/items", { body, headers: { "Content-Type": "application/json" } });
        console.log(r.status, r.body);
      }
    })();
   """, ["201 {\"received\":\"Lamp\"}", "400 {\"error\":\"Invalid JSON\"}", "413 {\"error\":\"Body too large\"}"], ["Calling JSON.parse on the body without try/catch, so bad input crashes the handler."], "Answer 415 when Content-Type is not application/json.", ["request body", "streams", "400"], "HTTP", "shop API", difficulty="intermediate"),
  EX("static-files", "Serving files with the right type", "Map file extensions to Content-Type and refuse paths that try to leave the public folder.", """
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
   """, ["200 text/html; charset=utf-8 <h1>Shop</h1>", "200 text/css h1{color:teal}", "404 - Not found", "403 - Forbidden"], ["Joining the URL path to a folder without checking the result, which lets ../ read any file on the server."], "Add a 1-hour Cache-Control header for .css files.", ["static files", "path traversal", "MIME types"], "HTTP", "website", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "status-404", "title": "The right status code", "objective": "Answer a missing product with 404 instead of 200.",
   "starter": """
    const products = { 1: "Desk lamp", 2: "Notebook" };
    const server = academy.createServer((req, res) => {
      const id = req.url.split("/").pop();
      const name = products[id];
      res.setHeader("Content-Type", "application/json");
      res.end(JSON.stringify(name ? { id: Number(id), name } : { error: "Product not found" }));
    });
    (async () => {
      for (const url of ["/products/1", "/products/9"]) {
        const r = await server.request("GET", url);
        console.log(r.status, r.body);
      }
    })();
   """,
   "prediction": {"question": "What status does /products/9 get?", "options": ["404", "200", "500", "0"], "answer": 1, "explanation": "statusCode defaults to 200 and nothing changes it."},
   "instructions": ["Predict, then run.", "Set `res.statusCode = 404` when the product does not exist.", "Press **Run Tests**."],
   "sampleInput": "/products/1 and /products/9", "expectedOutput": "200 {\"id\":1,\"name\":\"Desk lamp\"}\n404 {\"error\":\"Product not found\"}",
   "hints": ["What does a client use to decide whether a request worked?", "The body says error but the status says success.", "if (!name) res.statusCode = 404;"],
   "solution": """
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
   """,
   "tests": [{"name": "Correct statuses", "kind": "output", "expect": ["200 {\"id\":1,\"name\":\"Desk lamp\"}", "404 {\"error\":\"Product not found\"}"]}]},
  {"type": "B", "slug": "send-json", "title": "A sendJson helper", "objective": "Write a helper that every handler can use to send JSON consistently.",
   "starter": """
    // sendJson(res, status, data) sets the status, sets Content-Type to "application/json; charset=utf-8",
    // sets Content-Length to the BYTE length of the JSON text, and ends the response with the JSON.
    const server = academy.createServer((req, res) => sendJson(res, 200, { city: "Zürich", temp: 4 }));
    server.request("GET", "/").then((r) => console.log(r.status, r.headers["content-type"], r.headers["content-length"], r.body));
   """,
   "instructions": ["Write `sendJson(res, status, data)`.", "Use TextEncoder to count bytes (ü is two bytes).", "Press **Run Tests**."],
   "sampleInput": "{ city: \"Zürich\", temp: 4 }", "expectedOutput": "200 application/json; charset=utf-8 27 {\"city\":\"Zürich\",\"temp\":4}",
   "hints": ["const body = JSON.stringify(data);", "new TextEncoder().encode(body).length gives the byte length.", "res.statusCode = status; res.setHeader(...); res.end(body);"],
   "solution": """
    function sendJson(res, status, data) {
      const body = JSON.stringify(data);
      res.statusCode = status;
      res.setHeader("Content-Type", "application/json; charset=utf-8");
      res.setHeader("Content-Length", new TextEncoder().encode(body).length);
      res.end(body);
    }
    const server = academy.createServer((req, res) => sendJson(res, 200, { city: "Zürich", temp: 4 }));
    server.request("GET", "/").then((r) => console.log(r.status, r.headers["content-type"], r.headers["content-length"], r.body));
   """,
   "tests": [{"name": "Sends JSON with headers", "kind": "output", "expect": ["200 application/json; charset=utf-8 27 {\"city\":\"Zürich\",\"temp\":4}"]},
             {"name": "Uses the status", "kind": "value", "expr": "academy.createServer((q, r) => sendJson(r, 418, [])).request(\"GET\", \"/\").then((r) => r.status + \" \" + r.body)", "expect": "418 []"}]},
  {"type": "C", "slug": "notes-server", "title": "A notes server", "objective": "Build a small server with list, create and read endpoints, validation and 404s.",
   "starter": """
    // createNotesServer() returns a server with:
    //   GET  /notes        -> 200 [{ id, text }, ...]
    //   POST /notes        -> body { text }; text must be a non-empty string (after trim) of at most 200 chars
    //                         201 { id, text } (ids start at 1), or 400 { error: "text is required" } / { error: "text is too long" }
    //                         invalid JSON -> 400 { error: "Invalid JSON" }
    //   GET  /notes/:id    -> 200 { id, text } or 404 { error: "Not found" }
    //   anything else      -> 404 { error: "Not found" }
    const server = createNotesServer();
    (async () => {
      const show = async (m, u, body) => { const r = await server.request(m, u, body === undefined ? {} : { body }); console.log(m, u, r.status, r.body); };
      await show("POST", "/notes", { text: "  Buy milk " });
      await show("POST", "/notes", { text: "" });
      await show("GET", "/notes");
      await show("GET", "/notes/1");
      await show("GET", "/notes/7");
    })().catch((e) => console.log(e.message));
   """,
   "instructions": ["Write `createNotesServer()` using academy.createServer.", "Store notes in an array inside the function, trimmed.", "Press **Run Tests**."],
   "sampleInput": "five requests", "expectedOutput": "POST /notes 201 {\"id\":1,\"text\":\"Buy milk\"}\nPOST /notes 400 {\"error\":\"text is required\"}\nGET /notes 200 [{\"id\":1,\"text\":\"Buy milk\"}]\nGET /notes/1 200 {\"id\":1,\"text\":\"Buy milk\"}\nGET /notes/7 404 {\"error\":\"Not found\"}",
   "hints": ["Write a send(res, status, data) helper first.", "Match /notes/:id with /^\\/notes\\/(\\d+)$/.", "Read the body with await req.text() and JSON.parse in try/catch."],
   "solution": """
    function createNotesServer() {
      const notes = [];
      let nextId = 1;
      const send = (res, status, data) => { res.statusCode = status; res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(data)); };
      return academy.createServer(async (req, res) => {
        const { pathname } = new URL(req.url, "http://localhost");
        if (pathname === "/notes" && req.method === "GET") return send(res, 200, notes);
        if (pathname === "/notes" && req.method === "POST") {
          let body;
          try { body = JSON.parse(await req.text()); } catch { return send(res, 400, { error: "Invalid JSON" }); }
          const text = typeof body?.text === "string" ? body.text.trim() : "";
          if (!text) return send(res, 400, { error: "text is required" });
          if (text.length > 200) return send(res, 400, { error: "text is too long" });
          const note = { id: nextId++, text };
          notes.push(note);
          return send(res, 201, note);
        }
        const match = pathname.match(/^\\/notes\\/(\\d+)$/);
        if (match && req.method === "GET") {
          const note = notes.find((n) => n.id === Number(match[1]));
          return note ? send(res, 200, note) : send(res, 404, { error: "Not found" });
        }
        send(res, 404, { error: "Not found" });
      });
    }
    const server = createNotesServer();
    (async () => {
      const show = async (m, u, body) => { const r = await server.request(m, u, body === undefined ? {} : { body }); console.log(m, u, r.status, r.body); };
      await show("POST", "/notes", { text: "  Buy milk " });
      await show("POST", "/notes", { text: "" });
      await show("GET", "/notes");
      await show("GET", "/notes/1");
      await show("GET", "/notes/7");
    })().catch((e) => console.log(e.message));
   """,
   "tests": [{"name": "Handles the requests", "kind": "output", "expect": ["POST /notes 201 {\"id\":1,\"text\":\"Buy milk\"}", "POST /notes 400 {\"error\":\"text is required\"}", "GET /notes 200 [{\"id\":1,\"text\":\"Buy milk\"}]", "GET /notes/1 200 {\"id\":1,\"text\":\"Buy milk\"}", "GET /notes/7 404 {\"error\":\"Not found\"}"]},
             {"name": "Invalid JSON", "kind": "value", "expr": "createNotesServer().request(\"POST\", \"/notes\", { body: \"{oops\" }).then((r) => r.status + \" \" + r.body)", "expect": "400 {\"error\":\"Invalid JSON\"}"},
             {"name": "Too long", "kind": "value", "expr": "createNotesServer().request(\"POST\", \"/notes\", { body: { text: \"x\".repeat(201) } }).then((r) => r.status)", "expect": 400},
             {"name": "Unknown route", "kind": "value", "expr": "createNotesServer().request(\"DELETE\", \"/notes\").then((r) => r.status)", "expect": 404}]}
 ],
 "prediction": {"code": "const server = academy.createServer((req, res) => {\n  res.statusCode = 201;\n  res.write(\"a\");\n  res.end(\"b\");\n});\nserver.request(\"POST\", \"/\").then((r) => console.log(r.status, r.body));\n", "question": "What is printed?", "options": ["200 b", "201 ab", "201 b", "201 a"], "answer": 1, "explanation": "write adds a chunk and end adds the last one; the status set before them is sent."},
 "debugging": "debug-111",
 "scenario": {"title": "A product API for a small shop", "text": "A shop's mobile app calls GET /products and POST /orders on a small Node server. The server validates every order body, answers 400 with a clear message for bad input, and logs 500 errors privately without showing stack traces to customers.", "code": "const statuses = { ok: 200, created: 201, bad: 400, missing: 404 };\nconsole.log(Object.entries(statuses).map(([k, v]) => k + \"=\" + v).join(\" \"));\n"},
 "quiz": [
  Q("q-111-1", "Concept", "What happens if a handler never calls res.end()?", ["Node sends 200 automatically", "The client waits until it times out", "The server crashes", "An empty 204 is sent"], 1, ["It does not.", "Correct.", "No.", "No."]),
  Q("q-111-2", "Concept", "Which status fits invalid JSON in a request body?", ["200", "400", "404", "500"], 1, ["No.", "Correct: the client sent bad input.", "The route exists.", "It is the client's mistake."]),
  Q("q-111-3", "Concept", "How do you read ?page=2 from req.url?", ["req.page", "new URL(req.url, \"http://localhost\").searchParams.get(\"page\")", "req.url.page", "JSON.parse(req.url)"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-111-4", "Identify the bug", "A static file server joins the URL path to public/ without checks. What is the risk?", ["Slow responses", "../ in the URL can read files outside public/", "Wrong MIME types", "None"], 1, ["Not the main risk.", "Correct: path traversal.", "Separate issue.", "There is one."]),
  Q("q-111-5", "Concept", "What does Content-Type tell the client?", ["The body's size", "The body's format", "The status", "The server name"], 1, ["That is Content-Length.", "Correct.", "No.", "No."]),
  Q("q-111-6", "Compare two solutions", "On an unexpected error, send the stack trace or a generic 500 message and log details privately?", ["Stack trace", "Generic message, log privately", "Either", "Close the connection"], 1, ["Leaks internals to attackers.", "Correct.", "No.", "Clients deserve a response."])
 ],
 "summary": ["createServer(handler) answers every request with req and res.", "Set the status and headers, then call end exactly once.", "Parse URLs and bodies safely; answer 4xx for bad input.", "Never leak internal errors."],
 "relatedProject": "project-45", "next": "lesson-112",
 "prompts": PR("Node.js HTTP servers", "Explain a request handler using a restaurant kitchen ticket that must always be completed and sent back as the analogy.", "Give me five small handlers and ask which status code and body each returns.", "My Node server hangs on some requests and never responds.", "Give me three small server exercises with fictional data and exact expected responses.", "Review my request handler for missing status codes, unsafe body parsing and leaked errors.")
}
D111 = {"id": "debug-111", "slug": "missing-return", "lesson": "lesson-111", "level": 5, "category": "HTTP server", "title": "The server logs an error after a 404", "env": "worker",
 "problem": "Requests for unknown users get a 404, but the server then logs an error, and in real Node it would crash with ERR_STREAM_WRITE_AFTER_END.",
 "reproduce": ["Press **Run Code**.", "Read the log after the 404 line.", "Trace what runs after the first res.end."],
 "expected": "404 {\"error\":\"No such user\"}\nhandler finished cleanly", "actual": "404 … then: Error: write after end",
 "broken": """
  const users = { ada: { name: "Ada" } };
  const server = academy.createServer((req, res) => {
    let ended = false;
    const end = (s, body) => { if (ended) throw new Error("write after end"); ended = true; res.statusCode = s; res.end(JSON.stringify(body)); };
    const user = users[req.url.slice(1)];
    if (!user) end(404, { error: "No such user" });
    end(200, user);
    console.log("handler finished cleanly");
  });
  server.request("GET", "/grace").then((r) => console.log(r.status, r.body));
 """,
 "fixed": """
  const users = { ada: { name: "Ada" } };
  const server = academy.createServer((req, res) => {
    let ended = false;
    const end = (s, body) => { if (ended) throw new Error("write after end"); ended = true; res.statusCode = s; res.end(JSON.stringify(body)); };
    const user = users[req.url.slice(1)];
    if (!user) { end(404, { error: "No such user" }); console.log("handler finished cleanly"); return; }
    end(200, user);
    console.log("handler finished cleanly");
  });
  server.request("GET", "/grace").then((r) => console.log(r.status, r.body));
 """,
 "hints": ["What runs after the 404 is sent?", "Sending a response does not stop the function.", "Return right after sending the 404."],
 "tests": [{"name": "One response per request", "kind": "output", "expect": ["handler finished cleanly", "404 {\"error\":\"No such user\"}"]}],
 "rootCause": "After sending the 404 the handler kept running and tried to send a second response, because there was no return.",
 "prevention": ["Write `return res.end(...)` or return immediately after sending.", "Keep one exit path per branch.", "Watch for ERR_STREAM_WRITE_AFTER_END / headers already sent errors."]}

# ------------------------------------------------------------------ Lesson 112
L112 = {
 "number": 112,
 "openingQuestion": "Two APIs can do the same job, yet one is a pleasure to use and the other is a guessing game. What makes an API predictable?",
 "objective": "Design REST APIs: resources and URLs, methods, status codes, consistent JSON and error shapes, filtering, pagination and versioning.",
 "prerequisites": ["lesson-111"], "estimatedMinutes": 55, "skills": ["server-side", "api-design"],
 "starter": {"code": "const routes = [\n  [\"GET\", \"/products\", \"list products\"],\n  [\"POST\", \"/products\", \"create a product\"],\n  [\"GET\", \"/products/:id\", \"read one product\"],\n  [\"PATCH\", \"/products/:id\", \"change some fields\"],\n  [\"DELETE\", \"/products/:id\", \"delete a product\"]\n];\nfor (const [method, path, meaning] of routes) console.log(method.padEnd(6), path.padEnd(14), meaning);\n",
  "note": SERVER_NOTE},
 "beginner": [
  "**REST** organises an API around **resources** (nouns such as products or orders), each with a URL: `/products` for the collection and `/products/42` for one item.",
  "The **HTTP method** says what to do: GET reads, POST creates, PUT replaces, PATCH changes some fields, DELETE removes.",
  "**Status codes** report the result: 200 OK, 201 Created (with the new item), 204 No Content (after a delete), 400 invalid input, 404 not found, 409 conflict.",
  "Keep responses **consistent**: the same field names everywhere, and one error shape such as `{ \"error\": { \"code\": \"VALIDATION\", \"message\": \"...\" } }`."
 ],
 "professional": [
  "Use query parameters for filtering, sorting and pagination (`/products?category=lamps&sort=-price&limit=20&page=2`) and return pagination metadata (total, page, limit) alongside the data.",
  "GET, PUT and DELETE should be **idempotent**: repeating them has the same effect as doing them once. POST is not, so clients retrying a POST can create duplicates; idempotency keys solve that.",
  "Version breaking changes (`/v2/products` or a header) and never silently change a field's meaning. Additive changes (new optional fields) are safe.",
  "Validate input against a schema and return all field errors at once, with field names, so client developers can fix requests quickly. Document the API (OpenAPI is the common format)."
 ],
 "definitions": [
  {"term": "REST", "definition": "An API style built on resources identified by URLs and manipulated with HTTP methods."},
  {"term": "Resource", "definition": "A thing the API exposes, such as a product, with its own URL."},
  {"term": "Idempotent", "definition": "Repeating the request has the same effect as making it once."},
  {"term": "Pagination", "definition": "Returning a large collection in pages with limit and page (or cursor) parameters."},
  {"term": "OpenAPI", "definition": "A standard format for describing REST APIs, used for documentation and client generation."}
 ],
 "visual": {"object": "object-085", "title": "REST route builder", "caption": "Pick a resource and an action to see the method, URL, status codes and response shape a REST API should use."},
 "examples": [
  EX("status-choice", "Choosing status codes", "A small table maps each outcome to the status a client expects.", """
    function statusFor(method, outcome) {
      const table = {
        "GET ok": 200, "POST ok": 201, "PUT ok": 200, "PATCH ok": 200, "DELETE ok": 204,
        "any invalid": 400, "any unauthenticated": 401, "any forbidden": 403, "any missing": 404, "any conflict": 409
      };
      return table[method + " " + outcome] ?? table["any " + outcome] ?? 500;
    }
    for (const [m, o] of [["POST", "ok"], ["DELETE", "ok"], ["PATCH", "invalid"], ["GET", "missing"], ["POST", "conflict"], ["GET", "exploded"]]) console.log(m.padEnd(6), o.padEnd(9), statusFor(m, o));
   """, ["POST   ok        201", "DELETE ok        204", "PATCH  invalid   400", "GET    missing   404", "POST   conflict  409", "GET    exploded  500"], ["Returning 200 with { error: ... } in the body, so clients cannot rely on the status."], "Add 422 for well-formed but semantically invalid input and decide when to use it.", ["status codes", "REST"], "API design", "shop API"),
  EX("filter-paginate", "Filtering, sorting and pagination", "Query parameters shape the collection; metadata tells the client how many pages exist.", """
    const products = Array.from({ length: 23 }, (_, i) => ({ id: i + 1, category: i % 3 === 0 ? "lamps" : "desks", price: 10 + ((i * 7) % 30) }));
    function list(url) {
      const q = new URL(url, "http://localhost").searchParams;
      let rows = products;
      if (q.get("category")) rows = rows.filter((p) => p.category === q.get("category"));
      const sort = q.get("sort");
      if (sort) { const key = sort.replace(/^-/, ""), dir = sort.startsWith("-") ? -1 : 1; rows = [...rows].sort((a, b) => (a[key] - b[key]) * dir || a.id - b.id); }
      const limit = Math.min(Number(q.get("limit")) || 10, 50), page = Math.max(Number(q.get("page")) || 1, 1);
      return { data: rows.slice((page - 1) * limit, page * limit).map((p) => p.id), meta: { total: rows.length, page, limit, pages: Math.ceil(rows.length / limit) } };
    }
    console.log(JSON.stringify(list("/products?category=lamps&limit=3")));
    console.log(JSON.stringify(list("/products?category=lamps&limit=3&page=3")));
    console.log(JSON.stringify(list("/products?sort=-price&limit=4")));
   """, ["{\"data\":[1,4,7],\"meta\":{\"total\":8,\"page\":1,\"limit\":3,\"pages\":3}}", "{\"data\":[19,22],\"meta\":{\"total\":8,\"page\":3,\"limit\":3,\"pages\":3}}", "{\"data\":[18,5,22,9],\"meta\":{\"total\":23,\"page\":1,\"limit\":4,\"pages\":6}}"], ["Returning every row with no limit, which gets slower as data grows."], "Add a cursor (after=id) style of pagination.", ["query parameters", "pagination"], "API design", "catalogue", difficulty="intermediate"),
  EX("error-shape", "One error shape for every endpoint", "Clients write one error handler when every error looks the same.", """
    class ApiError extends Error {
      constructor(status, code, message, details) { super(message); this.status = status; this.code = code; this.details = details; }
    }
    function toResponse(error) {
      if (error instanceof ApiError) return { status: error.status, body: { error: { code: error.code, message: error.message, ...(error.details && { details: error.details }) } } };
      return { status: 500, body: { error: { code: "INTERNAL", message: "Something went wrong" } } };
    }
    console.log(JSON.stringify(toResponse(new ApiError(404, "NOT_FOUND", "Product 9 not found"))));
    console.log(JSON.stringify(toResponse(new ApiError(400, "VALIDATION", "Invalid product", [{ field: "price", message: "must be positive" }]))));
    console.log(JSON.stringify(toResponse(new TypeError("cannot read properties of undefined"))));
   """, ["{\"status\":404,\"body\":{\"error\":{\"code\":\"NOT_FOUND\",\"message\":\"Product 9 not found\"}}}", "{\"status\":400,\"body\":{\"error\":{\"code\":\"VALIDATION\",\"message\":\"Invalid product\",\"details\":[{\"field\":\"price\",\"message\":\"must be positive\"}]}}}", "{\"status\":500,\"body\":{\"error\":{\"code\":\"INTERNAL\",\"message\":\"Something went wrong\"}}}"], ["Every endpoint inventing its own error format."], "Add a requestId to every error so support can find the log entry.", ["error handling", "consistency"], "API design", "shop API", difficulty="intermediate"),
  EX("crud-api", "A complete resource", "List, create, read, update and delete products with validation and the right statuses.", """
    const items = new Map([[1, { id: 1, name: "Desk lamp", price: 34.5 }]]);
    let nextId = 2;
    const send = (res, s, d) => { res.statusCode = s; if (d === undefined) return res.end(); res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(d)); };
    function validate(b, partial) {
      const errors = [];
      if (!partial || "name" in b) if (typeof b.name !== "string" || !b.name.trim()) errors.push("name is required");
      if (!partial || "price" in b) if (typeof b.price !== "number" || b.price <= 0) errors.push("price must be a positive number");
      return errors;
    }
    const server = academy.createServer(async (req, res) => {
      const m = new URL(req.url, "http://x").pathname.match(/^\\/products(?:\\/(\\d+))?$/);
      if (!m) return send(res, 404, { error: "Not found" });
      const id = m[1] && Number(m[1]);
      const body = ["POST", "PATCH"].includes(req.method) ? await req.json() : null;
      if (!id && req.method === "GET") return send(res, 200, [...items.values()]);
      if (!id && req.method === "POST") { const e = validate(body); if (e.length) return send(res, 400, { errors: e }); const p = { id: nextId++, name: body.name, price: body.price }; items.set(p.id, p); return send(res, 201, p); }
      if (!items.has(id)) return send(res, 404, { error: "Not found" });
      if (req.method === "GET") return send(res, 200, items.get(id));
      if (req.method === "PATCH") { const e = validate(body, true); if (e.length) return send(res, 400, { errors: e }); Object.assign(items.get(id), body); return send(res, 200, items.get(id)); }
      if (req.method === "DELETE") { items.delete(id); return send(res, 204); }
      send(res, 405, { error: "Method not allowed" });
    });
    (async () => {
      const calls = [["POST", "/products", { name: "Notebook", price: 4.25 }], ["POST", "/products", { name: "", price: -1 }], ["PATCH", "/products/1", { price: 29.99 }], ["DELETE", "/products/2"], ["GET", "/products/2"], ["GET", "/products"]];
      for (const [m, u, b] of calls) { const r = await server.request(m, u, b ? { body: b } : {}); console.log(m, u, r.status, r.body); }
    })();
   """, ["POST /products 201 {\"id\":2,\"name\":\"Notebook\",\"price\":4.25}", "POST /products 400 {\"errors\":[\"name is required\",\"price must be a positive number\"]}", "PATCH /products/1 200 {\"id\":1,\"name\":\"Desk lamp\",\"price\":29.99}", "DELETE /products/2 204 ", "GET /products/2 404 {\"error\":\"Not found\"}", "GET /products 200 [{\"id\":1,\"name\":\"Desk lamp\",\"price\":29.99}]"], ["Letting PATCH copy any field from the body, including id."], "Only copy known fields (name, price) in PATCH.", ["CRUD", "validation", "REST"], "API design", "product API", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "created-status", "title": "Created, not OK", "objective": "Answer a successful POST with 201 and a Location header.",
   "starter": """
    const users = [];
    const server = academy.createServer(async (req, res) => {
      const body = await req.json();
      const user = { id: users.length + 1, name: body.name };
      users.push(user);
      res.setHeader("Content-Type", "application/json");
      res.end(JSON.stringify(user));
    });
    server.request("POST", "/users", { body: { name: "Ada" } }).then((r) => console.log(r.status, r.headers.location, r.body));
   """,
   "prediction": {"question": "What status and Location does the client get?", "options": ["201 /users/1", "200 undefined", "201 undefined", "200 /users/1"], "answer": 1, "explanation": "Nothing sets the status or the Location header."},
   "instructions": ["Predict, then run.", "Set status 201 and a `Location` header pointing at `/users/<id>`.", "Press **Run Tests**."],
   "sampleInput": "POST /users { name: \"Ada\" }", "expectedOutput": "201 /users/1 {\"id\":1,\"name\":\"Ada\"}",
   "hints": ["Which status means a resource was created?", "Location tells the client the new URL.", "res.statusCode = 201; res.setHeader(\"Location\", \"/users/\" + user.id);"],
   "solution": """
    const users = [];
    const server = academy.createServer(async (req, res) => {
      const body = await req.json();
      const user = { id: users.length + 1, name: body.name };
      users.push(user);
      res.statusCode = 201;
      res.setHeader("Location", "/users/" + user.id);
      res.setHeader("Content-Type", "application/json");
      res.end(JSON.stringify(user));
    });
    server.request("POST", "/users", { body: { name: "Ada" } }).then((r) => console.log(r.status, r.headers.location, r.body));
   """,
   "tests": [{"name": "201 with Location", "kind": "output", "expect": ["201 /users/1 {\"id\":1,\"name\":\"Ada\"}"]}]},
  {"type": "B", "slug": "validate-product", "title": "Validate a product body", "objective": "Return every validation problem with its field name.",
   "starter": """
    // validateProduct(body) returns an array of { field, message } (empty when valid), checking in this order:
    //   name: string, 2-60 characters after trim           -> "must be 2-60 characters"
    //   price: number greater than 0                        -> "must be a positive number"
    //   category: one of "lamps", "desks", "chairs"         -> "must be one of lamps, desks, chairs"
    //   tags (optional): array of strings                   -> "must be an array of strings"
    console.log(JSON.stringify(validateProduct({ name: "X", price: 0, category: "beds", tags: ["a", 2] })));
    console.log(JSON.stringify(validateProduct({ name: "Desk lamp", price: 34.5, category: "lamps" })));
   """,
   "instructions": ["Write `validateProduct(body)`.", "Collect all problems; do not stop at the first.", "Press **Run Tests**."],
   "sampleInput": "an invalid and a valid body", "expectedOutput": "[{\"field\":\"name\",\"message\":\"must be 2-60 characters\"},{\"field\":\"price\",\"message\":\"must be a positive number\"},{\"field\":\"category\",\"message\":\"must be one of lamps, desks, chairs\"},{\"field\":\"tags\",\"message\":\"must be an array of strings\"}]\n[]",
   "hints": ["const errors = []; const add = (field, message) => errors.push({ field, message });", "typeof body.name === \"string\" && body.name.trim().length between 2 and 60", "tags: body.tags !== undefined && !(Array.isArray(body.tags) && body.tags.every((t) => typeof t === \"string\"))"],
   "solution": """
    function validateProduct(body) {
      const errors = [];
      const add = (field, message) => errors.push({ field, message });
      const name = typeof body.name === "string" ? body.name.trim() : "";
      if (name.length < 2 || name.length > 60) add("name", "must be 2-60 characters");
      if (typeof body.price !== "number" || !(body.price > 0)) add("price", "must be a positive number");
      if (!["lamps", "desks", "chairs"].includes(body.category)) add("category", "must be one of lamps, desks, chairs");
      if (body.tags !== undefined && !(Array.isArray(body.tags) && body.tags.every((t) => typeof t === "string"))) add("tags", "must be an array of strings");
      return errors;
    }
    console.log(JSON.stringify(validateProduct({ name: "X", price: 0, category: "beds", tags: ["a", 2] })));
    console.log(JSON.stringify(validateProduct({ name: "Desk lamp", price: 34.5, category: "lamps" })));
   """,
   "tests": [{"name": "Reports all problems", "kind": "output", "expect": ["[{\"field\":\"name\",\"message\":\"must be 2-60 characters\"},{\"field\":\"price\",\"message\":\"must be a positive number\"},{\"field\":\"category\",\"message\":\"must be one of lamps, desks, chairs\"},{\"field\":\"tags\",\"message\":\"must be an array of strings\"}]", "[]"]},
             {"name": "Price as text is invalid", "kind": "value", "expr": "validateProduct({ name: \"Lamp\", price: \"5\", category: \"lamps\" }).map((e) => e.field).join()", "expect": "price"}]},
  {"type": "C", "slug": "paginate", "title": "A pagination helper", "objective": "Write a reusable paginate function with links for the next and previous pages.",
   "starter": """
    // paginate(rows, query, basePath) where query is a URLSearchParams with optional page and limit:
    //   limit defaults to 10, must be 1-100 (clamp); page defaults to 1, at least 1
    //   returns { data, meta: { page, limit, total, pages }, links: { next, prev } }
    //   links are full paths like "/orders?page=3&limit=5", or null when there is no such page
    const rows = Array.from({ length: 12 }, (_, i) => i + 1);
    console.log(JSON.stringify(paginate(rows, new URLSearchParams("page=2&limit=5"), "/orders")));
    console.log(JSON.stringify(paginate(rows, new URLSearchParams("limit=500"), "/orders").meta));
   """,
   "instructions": ["Write `paginate(rows, query, basePath)`.", "pages is at least 1, even for an empty list.", "Press **Run Tests**."],
   "sampleInput": "12 rows, page 2, limit 5", "expectedOutput": "{\"data\":[6,7,8,9,10],\"meta\":{\"page\":2,\"limit\":5,\"total\":12,\"pages\":3},\"links\":{\"next\":\"/orders?page=3&limit=5\",\"prev\":\"/orders?page=1&limit=5\"}}\n{\"page\":1,\"limit\":100,\"total\":12,\"pages\":1}",
   "hints": ["Number(query.get(\"limit\")) || 10, then Math.min(Math.max(...)).", "pages = Math.max(1, Math.ceil(total / limit)).", "const link = (p) => `${basePath}?page=${p}&limit=${limit}`;"],
   "solution": """
    function paginate(rows, query, basePath) {
      const limit = Math.min(Math.max(Math.floor(Number(query.get("limit")) || 10), 1), 100);
      const page = Math.max(Math.floor(Number(query.get("page")) || 1), 1);
      const total = rows.length, pages = Math.max(1, Math.ceil(total / limit));
      const link = (p) => `${basePath}?page=${p}&limit=${limit}`;
      return {
        data: rows.slice((page - 1) * limit, page * limit),
        meta: { page, limit, total, pages },
        links: { next: page < pages ? link(page + 1) : null, prev: page > 1 ? link(page - 1) : null }
      };
    }
    const rows = Array.from({ length: 12 }, (_, i) => i + 1);
    console.log(JSON.stringify(paginate(rows, new URLSearchParams("page=2&limit=5"), "/orders")));
    console.log(JSON.stringify(paginate(rows, new URLSearchParams("limit=500"), "/orders").meta));
   """,
   "tests": [{"name": "Paginates with links", "kind": "output", "expect": ["{\"data\":[6,7,8,9,10],\"meta\":{\"page\":2,\"limit\":5,\"total\":12,\"pages\":3},\"links\":{\"next\":\"/orders?page=3&limit=5\",\"prev\":\"/orders?page=1&limit=5\"}}", "{\"page\":1,\"limit\":100,\"total\":12,\"pages\":1}"]},
             {"name": "Empty list", "kind": "value", "expr": "JSON.stringify(paginate([], new URLSearchParams(\"\"), \"/x\").links)", "expect": "{\"next\":null,\"prev\":null}"},
             {"name": "Bad numbers fall back", "kind": "value", "expr": "JSON.stringify(paginate([1, 2], new URLSearchParams(\"page=-3&limit=abc\"), \"/x\").meta)", "expect": "{\"page\":1,\"limit\":10,\"total\":2,\"pages\":1}"}]}
 ],
 "prediction": {"code": "const calls = [\"DELETE /cart/7\", \"DELETE /cart/7\", \"POST /orders\", \"POST /orders\"];\nconst state = { cart7: true, orders: 0 };\nfor (const c of calls) { if (c.startsWith(\"DELETE\")) state.cart7 = false; else state.orders++; }\nconsole.log(state.cart7, state.orders);\n", "question": "What is printed?", "options": ["false 2", "false 1", "true 2", "false 0"], "answer": 0, "explanation": "Deleting twice leaves the same state (idempotent); posting twice creates two orders (not idempotent)."},
 "debugging": "debug-112",
 "scenario": {"title": "A public product API", "text": "A furniture shop publishes its catalogue API for partner sites. Consistent URLs, pagination metadata and one error shape mean partners integrate in a day, and the /v1 prefix lets the shop launch /v2 later without breaking them.", "code": "console.log([\"GET /v1/products?page=1&limit=20\", \"GET /v1/products/42\"].join(\"\\n\"));\n"},
 "quiz": [
  Q("q-112-1", "Concept", "Which URL best names a collection of orders?", ["/getOrders", "/orders", "/order-list.json", "/api?action=orders"], 1, ["Verbs belong in the method.", "Correct.", "No.", "No."]),
  Q("q-112-2", "Concept", "Which method changes only some fields?", ["PUT", "PATCH", "POST", "GET"], 1, ["PUT replaces the whole resource.", "Correct.", "POST creates.", "GET reads."]),
  Q("q-112-3", "Concept", "What status fits a successful DELETE with no body?", ["200", "201", "204", "404"], 2, ["Possible with a body.", "That is for creation.", "Correct.", "No."]),
  Q("q-112-4", "Concept", "Which method is NOT idempotent?", ["GET", "PUT", "DELETE", "POST"], 3, ["It is.", "It is.", "It is.", "Correct."]),
  Q("q-112-5", "Identify the bug", "An API returns 200 with { error: \"Not found\" }. What is wrong?", ["Nothing", "The status should be 404 so clients can rely on it", "It should be XML", "The message is too short"], 1, ["Clients check statuses.", "Correct.", "No.", "No."]),
  Q("q-112-6", "Compare two solutions", "Return validation errors one at a time or all at once with field names?", ["One at a time", "All at once with field names", "Only a count", "Only in logs"], 1, ["Slow to fix.", "Correct.", "Not enough.", "Clients need them."])
 ],
 "summary": ["Resources are nouns with URLs; methods are the verbs.", "Use precise status codes and one error shape.", "Filter, sort and paginate with query parameters and metadata.", "Version breaking changes."],
 "relatedProject": "project-45", "next": "lesson-113",
 "prompts": PR("REST API design", "Explain REST resources and methods using a library catalogue as the analogy.", "Give me five API requests and ask which status code each should return.", "My API returns 200 for errors and the client team keeps missing failures.", "Give me three API design exercises with fictional resources.", "Review my API routes for inconsistent naming, wrong status codes and missing pagination.")
}
D112 = {"id": "debug-112", "slug": "page-off-by-one", "lesson": "lesson-112", "level": 5, "category": "API design", "title": "Page 1 skips the first products", "env": "worker",
 "problem": "GET /products?page=1&limit=2 should return products 1 and 2, but returns 3 and 4.",
 "reproduce": ["Press **Run Code**.", "Compare page 1 with the full list.", "Check how the start index is calculated."],
 "expected": "page 1: 1,2\npage 2: 3,4", "actual": "page 1: 3,4\npage 2: 5",
 "broken": """
  const products = [1, 2, 3, 4, 5];
  function page(n, limit) {
    const start = n * limit;
    return products.slice(start, start + limit);
  }
  console.log("page 1: " + page(1, 2).join(","));
  console.log("page 2: " + page(2, 2).join(","));
 """,
 "fixed": """
  const products = [1, 2, 3, 4, 5];
  function page(n, limit) {
    const start = (n - 1) * limit;
    return products.slice(start, start + limit);
  }
  console.log("page 1: " + page(1, 2).join(","));
  console.log("page 2: " + page(2, 2).join(","));
 """,
 "hints": ["Where should page 1 start?", "Pages are numbered from 1 but array indexes from 0.", "start = (n - 1) * limit"],
 "tests": [{"name": "Pages start at the beginning", "kind": "output", "expect": ["page 1: 1,2", "page 2: 3,4"]}],
 "rootCause": "Pages are numbered from 1, but the start index used n * limit as if pages started at 0, skipping the first page of results.",
 "prevention": ["Test page 1 and the last page explicitly.", "Return meta.total and check it against the data.", "Document whether pages start at 0 or 1."]}

# ------------------------------------------------------------------ Lesson 113
L113 = {
 "number": 113,
 "openingQuestion": "As an API grows, every handler starts with the same checks: logging, parsing, authentication. How do frameworks keep that shared work in one place?",
 "objective": "Build routing with URL parameters and a middleware pipeline: logging, body parsing, authentication and centralised error handling, in the right order.",
 "prerequisites": ["lesson-112"], "estimatedMinutes": 55, "skills": ["server-side", "middleware"],
 "starter": {"code": "function compose(middleware) {\n  return (ctx) => {\n    let i = -1;\n    const next = () => { i++; return middleware[i] ? middleware[i](ctx, next) : undefined; };\n    return next();\n  };\n}\nconst run = compose([\n  (ctx, next) => { console.log(\"1 before\"); next(); console.log(\"1 after\"); },\n  (ctx, next) => { console.log(\"2 before\"); next(); console.log(\"2 after\"); },\n  (ctx) => console.log(\"handler for\", ctx.url)\n]);\nrun({ url: \"/products\" });\n",
  "note": SERVER_NOTE},
 "beginner": [
  "A **router** picks the handler for a request from its method and path. Patterns like `/products/:id` capture parts of the URL as **parameters** (`params.id`).",
  "**Middleware** is a function that runs before (and sometimes after) the handler. Each one receives the request, can change it or answer it, and calls `next()` to pass control on.",
  "Common middleware: logging every request, parsing JSON bodies, checking authentication, adding security headers and handling errors.",
  "Order matters: the body parser must run before a handler reads the body, and authentication must run before protected routes."
 ],
 "professional": [
  "Express uses `(req, res, next)`; Koa and Hono use `(ctx, next)` with async/await so code after `await next()` runs on the way back out, which is ideal for timing and headers.",
  "Put one error-handling middleware at the outside (or at the end in Express, with four parameters) so any thrown error becomes a consistent JSON error response.",
  "Answer 405 Method Not Allowed (with an Allow header) when the path exists but the method does not, and 404 when the path does not exist.",
  "Keep middleware small and single-purpose, and keep business logic out of it. Group routes by resource into separate router modules."
 ],
 "definitions": [
  {"term": "Router", "definition": "Code that maps a method and path to a handler."},
  {"term": "Route parameter", "definition": "A named part of a path pattern, such as :id in /products/:id."},
  {"term": "Middleware", "definition": "A function in the request pipeline that can inspect, change or answer a request and pass control on with next()."},
  {"term": "Pipeline", "definition": "The ordered chain of middleware and the final handler."},
  {"term": "Error middleware", "definition": "Middleware that catches errors from later steps and turns them into responses."}
 ],
 "visual": {"object": "object-087", "title": "Middleware execution visualizer", "caption": "Step a request through each middleware on the way in and back out, and see where an error is caught."},
 "examples": [
  EX("match-route", "Matching routes with parameters", "Turn /products/:id into a regular expression and collect the named parts.", """
    function compile(pattern) {
      const names = [];
      const re = new RegExp("^" + pattern.replace(/:(\\w+)/g, (_, n) => { names.push(n); return "([^/]+)"; }) + "$");
      return (path) => { const m = path.match(re); return m && Object.fromEntries(names.map((n, i) => [n, decodeURIComponent(m[i + 1])])); };
    }
    const routes = [["GET", "/products", "list"], ["GET", "/products/:id", "read"], ["GET", "/users/:userId/orders/:orderId", "order"]].map(([m, p, name]) => ({ m, match: compile(p), name }));
    function find(method, path) {
      for (const r of routes) { const params = r.method === undefined && r.m === method && r.match(path); if (params) return r.name + " " + JSON.stringify(params); }
      return "no route";
    }
    console.log(find("GET", "/products"));
    console.log(find("GET", "/products/42"));
    console.log(find("GET", "/users/7/orders/a%20b"));
    console.log(find("POST", "/products/42"));
   """, ["list {}", "read {\"id\":\"42\"}", "order {\"userId\":\"7\",\"orderId\":\"a b\"}", "no route"], ["Forgetting the ^ and $ anchors, so /products also matches /products/42/reviews."], "Return 405 when the path matches but the method does not.", ["routing", "regular expressions"], "routing", "shop API"),
  EX("async-onion", "The onion: before and after", "With async middleware, code after await next() runs on the way back, which is how timing works.", """
    async function runPipeline(middleware, ctx) {
      const dispatch = async (i) => { if (i < middleware.length) await middleware[i](ctx, () => dispatch(i + 1)); };
      await dispatch(0);
      return ctx;
    }
    const steps = [];
    const timer = async (ctx, next) => { steps.push("timer start"); await next(); steps.push("timer end"); ctx.headers["x-response-time"] = "3ms"; };
    const logger = async (ctx, next) => { steps.push("log " + ctx.method + " " + ctx.path); await next(); steps.push("log status " + ctx.status); };
    const handler = async (ctx) => { steps.push("handler"); ctx.status = 200; ctx.body = "ok"; };
    runPipeline([timer, logger, handler], { method: "GET", path: "/", headers: {} }).then((ctx) => {
      console.log(steps.join(" → "));
      console.log(ctx.headers);
    });
   """, ["timer start → log GET / → handler → log status 200 → timer end", "{\"x-response-time\": \"3ms\"}"], ["Forgetting to await next(), so the after-code runs before the handler finishes."], "Add a middleware that sets an X-Request-Id header.", ["middleware", "async/await"], "middleware", "web server", difficulty="intermediate"),
  EX("auth-middleware", "Middleware that stops the request", "A middleware can answer the request itself and not call next().", """
    const tokens = { "token-ada": { name: "Ada", role: "admin" }, "token-sam": { name: "Sam", role: "staff" } };
    const requireUser = (ctx, next) => {
      const token = (ctx.headers.authorization || "").replace(/^Bearer /, "");
      ctx.user = tokens[token];
      if (!ctx.user) { ctx.status = 401; ctx.body = "Sign in first"; return; }
      return next();
    };
    const requireRole = (role) => (ctx, next) => {
      if (ctx.user.role !== role) { ctx.status = 403; ctx.body = "Admins only"; return; }
      return next();
    };
    const handler = (ctx) => { ctx.status = 200; ctx.body = "Report for " + ctx.user.name; };
    function run(chain, ctx) { const go = (i) => chain[i] && chain[i](ctx, () => go(i + 1)); go(0); return ctx.status + " " + ctx.body; }
    for (const auth of [undefined, "Bearer token-sam", "Bearer token-ada"]) console.log(run([requireUser, requireRole("admin"), handler], { headers: { authorization: auth } }));
   """, ["401 Sign in first", "403 Admins only", "200 Report for Ada"], ["Checking the role before checking that a user exists, which throws on ctx.user.role."], "Allow a list of roles in requireRole.", ["authentication middleware", "401 vs 403"], "middleware", "admin area", difficulty="intermediate"),
  EX("mini-framework", "A small framework on createServer", "Routing, middleware and an error handler together, in about thirty lines.", """
    function createApp() {
      const middleware = [], routes = [];
      const app = {
        use: (fn) => { middleware.push(fn); return app; },
        route: (method, pattern, handler) => { const keys = []; const re = new RegExp("^" + pattern.replace(/:(\\w+)/g, (_, k) => (keys.push(k), "([^/]+)")) + "$"); routes.push({ method, re, keys, handler }); return app; },
        server: () => academy.createServer(async (req, res) => {
          const ctx = { req, method: req.method, path: new URL(req.url, "http://x").pathname, status: 404, body: { error: "Not found" }, params: {} };
          const router = async () => {
            const hits = routes.filter((r) => r.re.test(ctx.path));
            const r = hits.find((h) => h.method === ctx.method);
            if (!r) { if (hits.length) { ctx.status = 405; ctx.body = { error: "Method not allowed" }; } return; }
            r.keys.forEach((k, i) => (ctx.params[k] = ctx.path.match(r.re)[i + 1]));
            ctx.status = 200; await r.handler(ctx);
          };
          const chain = [...middleware, router];
          const dispatch = (i) => chain[i] ? Promise.resolve(chain[i](ctx, () => dispatch(i + 1))) : Promise.resolve();
          await dispatch(0);
          res.statusCode = ctx.status; res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(ctx.body));
        })
      };
      return app;
    }
    const log = [];
    const app = createApp()
      .use(async (ctx, next) => { try { await next(); } catch (e) { ctx.status = 500; ctx.body = { error: "Internal error" }; log.push("logged: " + e.message); } })
      .use(async (ctx, next) => { await next(); log.push(ctx.method + " " + ctx.path + " " + ctx.status); })
      .route("GET", "/products/:id", (ctx) => { ctx.body = { id: Number(ctx.params.id) }; })
      .route("GET", "/boom", () => { throw new Error("database offline"); });
    const server = app.server();
    (async () => {
      for (const [m, u] of [["GET", "/products/5"], ["POST", "/products/5"], ["GET", "/nope"], ["GET", "/boom"]]) { const r = await server.request(m, u); console.log(r.status, r.body); }
      console.log(log.join(" | "));
    })();
   """, ["200 {\"id\":5}", "405 {\"error\":\"Method not allowed\"}", "404 {\"error\":\"Not found\"}", "500 {\"error\":\"Internal error\"}", "GET /products/5 200 | POST /products/5 405 | GET /nope 404 | logged: database offline"], ["Putting the error handler after the routes, where it cannot catch their errors."], "Add a JSON body-parsing middleware that sets ctx.body for POST requests.", ["frameworks", "error middleware"], "middleware", "API framework", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "middleware-order", "title": "Middleware order", "objective": "Put the body parser before the handler that needs it.",
   "starter": """
    const parseJson = (ctx, next) => { ctx.body = JSON.parse(ctx.raw); return next(); };
    const createOrder = (ctx, next) => { ctx.result = "order for " + (ctx.body ? ctx.body.item : "nothing"); return next(); };
    const chain = [createOrder, parseJson];
    function run(chain, ctx) { const go = (i) => chain[i] ? chain[i](ctx, () => go(i + 1)) : undefined; go(0); return ctx; }
    console.log(run(chain, { raw: '{"item":"lamp"}' }).result);
   """,
   "prediction": {"question": "What is printed?", "options": ["order for lamp", "order for nothing", "undefined", "An error"], "answer": 1, "explanation": "createOrder runs first, before the body has been parsed."},
   "instructions": ["Predict, then run.", "Reorder the chain so parsing happens first.", "Press **Run Tests**."],
   "sampleInput": "raw JSON body", "expectedOutput": "order for lamp",
   "hints": ["Middleware runs in array order.", "Which step needs the other's result?", "const chain = [parseJson, createOrder];"],
   "solution": """
    const parseJson = (ctx, next) => { ctx.body = JSON.parse(ctx.raw); return next(); };
    const createOrder = (ctx, next) => { ctx.result = "order for " + (ctx.body ? ctx.body.item : "nothing"); return next(); };
    const chain = [parseJson, createOrder];
    function run(chain, ctx) { const go = (i) => chain[i] ? chain[i](ctx, () => go(i + 1)) : undefined; go(0); return ctx; }
    console.log(run(chain, { raw: '{"item":"lamp"}' }).result);
   """,
   "tests": [{"name": "Parses first", "kind": "output", "expect": ["order for lamp"]}]},
  {"type": "B", "slug": "route-matcher", "title": "A route matcher", "objective": "Match paths against patterns with :params and a * wildcard.",
   "starter": """
    // matchRoute(pattern, path) returns an object of params, or null when it does not match.
    //   :name matches one segment (no /), decoded with decodeURIComponent
    //   a final * matches the rest of the path and is stored as params["*"]
    //   a trailing slash on the path is ignored ("/a/" matches "/a")
    console.log(JSON.stringify(matchRoute("/products/:id", "/products/42")));
    console.log(JSON.stringify(matchRoute("/files/*", "/files/docs/2026/report.pdf")));
    console.log(JSON.stringify(matchRoute("/products/:id", "/products/42/reviews")));
   """,
   "instructions": ["Write `matchRoute(pattern, path)`.", "Escape nothing fancy: patterns only use letters, /, :name and a final *.", "Press **Run Tests**."],
   "sampleInput": "three patterns", "expectedOutput": "{\"id\":\"42\"}\n{\"*\":\"docs/2026/report.pdf\"}\nnull",
   "hints": ["Build a RegExp: replace :name with ([^/]+) and a final * with (.*).", "Remove a trailing slash from the path unless it is just \"/\".", "Anchor with ^ and $."],
   "solution": """
    function matchRoute(pattern, path) {
      const keys = [];
      const source = pattern.replace(/:(\\w+)/g, (_, k) => { keys.push(k); return "([^/]+)"; }).replace(/\\*$/, () => { keys.push("*"); return "(.*)"; });
      const clean = path.length > 1 ? path.replace(/\\/$/, "") : path;
      const m = clean.match(new RegExp("^" + source + "$"));
      return m ? Object.fromEntries(keys.map((k, i) => [k, decodeURIComponent(m[i + 1])])) : null;
    }
    console.log(JSON.stringify(matchRoute("/products/:id", "/products/42")));
    console.log(JSON.stringify(matchRoute("/files/*", "/files/docs/2026/report.pdf")));
    console.log(JSON.stringify(matchRoute("/products/:id", "/products/42/reviews")));
   """,
   "tests": [{"name": "Matches patterns", "kind": "output", "expect": ["{\"id\":\"42\"}", "{\"*\":\"docs/2026/report.pdf\"}", "null"]},
             {"name": "Trailing slash and decoding", "kind": "value", "expr": "JSON.stringify(matchRoute(\"/tags/:tag\", \"/tags/web%20dev/\"))", "expect": "{\"tag\":\"web dev\"}"},
             {"name": "No params", "kind": "value", "expr": "JSON.stringify(matchRoute(\"/health\", \"/health\"))", "expect": "{}"}]},
  {"type": "C", "slug": "rate-limit", "title": "Rate-limiting middleware", "objective": "Write middleware that limits each client to a number of requests per time window.",
   "starter": """
    // rateLimit({ limit, windowMs, now }) returns middleware (ctx, next).
    //   Clients are identified by ctx.ip. now() returns the current time in ms (injected so tests control time).
    //   Within a window starting at a client's first request, allow `limit` requests; after that set
    //   ctx.status = 429, ctx.body = "Too many requests", ctx.headers["retry-after"] = seconds until the window ends (rounded up)
    //   and do not call next(). When the window has passed, start a new one.
    //   Allowed requests set ctx.headers["x-ratelimit-remaining"] to the requests left, then call next().
    let time = 0;
    const limiter = rateLimit({ limit: 2, windowMs: 10000, now: () => time });
    const handle = (ip) => { const ctx = { ip, headers: {}, status: 200, body: "ok" }; limiter(ctx, () => {}); return ctx.status + " " + JSON.stringify(ctx.headers); };
    console.log(handle("1.1.1.1"));
    console.log(handle("1.1.1.1"));
    time = 4000;
    console.log(handle("1.1.1.1"));
    console.log(handle("2.2.2.2"));
    time = 10000;
    console.log(handle("1.1.1.1"));
   """,
   "instructions": ["Write `rateLimit(options)`.", "Keep a Map from ip to { start, count }.", "Press **Run Tests**."],
   "sampleInput": "five requests from two clients", "expectedOutput": "200 {\"x-ratelimit-remaining\":\"1\"}\n200 {\"x-ratelimit-remaining\":\"0\"}\n429 {\"retry-after\":\"6\"}\n200 {\"x-ratelimit-remaining\":\"1\"}\n200 {\"x-ratelimit-remaining\":\"1\"}",
   "hints": ["If there is no entry or now() - entry.start >= windowMs, start a new window.", "Header values are strings: String(n).", "Math.ceil((entry.start + windowMs - now()) / 1000) gives retry-after."],
   "solution": """
    function rateLimit({ limit, windowMs, now }) {
      const clients = new Map();
      return (ctx, next) => {
        const t = now();
        let entry = clients.get(ctx.ip);
        if (!entry || t - entry.start >= windowMs) { entry = { start: t, count: 0 }; clients.set(ctx.ip, entry); }
        if (entry.count >= limit) {
          ctx.status = 429; ctx.body = "Too many requests";
          ctx.headers["retry-after"] = String(Math.ceil((entry.start + windowMs - t) / 1000));
          return;
        }
        entry.count++;
        ctx.headers["x-ratelimit-remaining"] = String(limit - entry.count);
        return next();
      };
    }
    let time = 0;
    const limiter = rateLimit({ limit: 2, windowMs: 10000, now: () => time });
    const handle = (ip) => { const ctx = { ip, headers: {}, status: 200, body: "ok" }; limiter(ctx, () => {}); return ctx.status + " " + JSON.stringify(ctx.headers); };
    console.log(handle("1.1.1.1"));
    console.log(handle("1.1.1.1"));
    time = 4000;
    console.log(handle("1.1.1.1"));
    console.log(handle("2.2.2.2"));
    time = 10000;
    console.log(handle("1.1.1.1"));
   """,
   "tests": [{"name": "Limits per client and window", "kind": "output", "expect": ["200 {\"x-ratelimit-remaining\":\"1\"}", "200 {\"x-ratelimit-remaining\":\"0\"}", "429 {\"retry-after\":\"6\"}", "200 {\"x-ratelimit-remaining\":\"1\"}", "200 {\"x-ratelimit-remaining\":\"1\"}"]},
             {"name": "Blocked requests do not reach the handler", "kind": "value", "expr": "(() => { let hits = 0; const m = rateLimit({ limit: 1, windowMs: 1000, now: () => 0 }); for (let i = 0; i < 3; i++) m({ ip: \"x\", headers: {} }, () => hits++); return hits; })()", "expect": 1}]}
 ],
 "prediction": {"code": "const order = [];\nconst a = async (next) => { order.push(\"a1\"); await next(); order.push(\"a2\"); };\nconst b = async (next) => { order.push(\"b1\"); await next(); order.push(\"b2\"); };\nconst h = async () => order.push(\"h\");\na(() => b(() => h())).then(() => console.log(order.join(\" \")));\n", "question": "What is printed?", "options": ["a1 b1 h a2 b2", "a1 b1 h b2 a2", "a1 a2 b1 b2 h", "h b2 a2 b1 a1"], "answer": 1, "explanation": "Each middleware's after-code runs as the stack unwinds, innermost first."},
 "debugging": "debug-113",
 "scenario": {"title": "Adding authentication to an API", "text": "A team adds sign-in to its internal API. Instead of editing forty handlers, they add one requireUser middleware to the router for /admin routes, and one error middleware that turns every thrown error into the same JSON shape.", "code": "const protectedPrefixes = [\"/admin\", \"/reports\"];\nconsole.log([\"/admin/users\", \"/products\"].map((p) => p + \": \" + (protectedPrefixes.some((x) => p.startsWith(x)) ? \"sign-in required\" : \"public\")).join(\"\\n\"));\n"},
 "quiz": [
  Q("q-113-1", "Concept", "What does middleware call to pass control on?", ["return", "next()", "res.end()", "throw"], 1, ["Return alone stops the chain.", "Correct.", "That answers the request.", "That signals an error."]),
  Q("q-113-2", "Concept", "In /users/:id/orders, what is :id?", ["A query parameter", "A route parameter", "A header", "A cookie"], 1, ["Queries come after ?.", "Correct.", "No.", "No."]),
  Q("q-113-3", "Concept", "Why must the error handler wrap the routes?", ["Speed", "It can only catch errors thrown inside the code it calls", "It must run last for logging", "Convention only"], 1, ["No.", "Correct.", "No.", "It matters."]),
  Q("q-113-4", "Identify the bug", "A logger records status 404 for every request, even successful ones. Why?", ["The logger is broken", "It logs before await next(), before the handler sets the status", "Statuses are cached", "The router is missing"], 1, ["No.", "Correct: log after next().", "No.", "No."]),
  Q("q-113-5", "Concept", "Path exists but method is wrong. Which status?", ["404", "405", "400", "500"], 1, ["The path exists.", "Correct.", "No.", "No."]),
  Q("q-113-6", "Compare two solutions", "Check authentication in every handler or in one middleware for the protected routes?", ["Every handler", "One middleware", "Both", "Neither"], 1, ["Easy to forget one.", "Correct.", "Duplicated.", "It is needed."])
 ],
 "summary": ["Routers map methods and paths (with params) to handlers.", "Middleware forms a pipeline; next() passes control on.", "Order matters: parse, authenticate, then handle.", "Wrap everything in one error handler."],
 "relatedProject": "project-45", "next": "lesson-114",
 "prompts": PR("routing and middleware", "Explain middleware using airport security checkpoints that every passenger walks through as the analogy.", "Give me five middleware chains and ask for the order of log lines.", "My error middleware does not catch errors thrown in route handlers.", "Give me three middleware to write (logging, auth, rate limiting) with tests.", "Review my router and middleware for wrong order, missing next() calls and duplicated checks.")
}
D113 = {"id": "debug-113", "slug": "missing-next", "lesson": "lesson-113", "level": 5, "category": "Middleware", "title": "Requests never reach the handler", "env": "worker",
 "problem": "After adding a logging middleware, every request ends with no response.",
 "reproduce": ["Press **Run Code**.", "Check which steps ran.", "Read the logging middleware."],
 "expected": "log GET /products\n200 [\"lamp\"]", "actual": "log GET /products\n0 (no response: res.end() was never called)",
 "broken": """
  const middleware = [
    (req, res, next) => { console.log("log " + req.method + " " + req.url); },
    (req, res) => { res.statusCode = 200; res.end(JSON.stringify(["lamp"])); }
  ];
  const server = academy.createServer((req, res) => {
    const go = (i) => middleware[i] && middleware[i](req, res, () => go(i + 1));
    go(0);
  });
  server.request("GET", "/products").then((r) => console.log(r.status, r.body));
 """,
 "fixed": """
  const middleware = [
    (req, res, next) => { console.log("log " + req.method + " " + req.url); next(); },
    (req, res) => { res.statusCode = 200; res.end(JSON.stringify(["lamp"])); }
  ];
  const server = academy.createServer((req, res) => {
    const go = (i) => middleware[i] && middleware[i](req, res, () => go(i + 1));
    go(0);
  });
  server.request("GET", "/products").then((r) => console.log(r.status, r.body));
 """,
 "hints": ["Does the logger let the request continue?", "Middleware must either respond or call next().", "Add next() at the end of the logger."],
 "tests": [{"name": "Request is answered", "kind": "output", "expect": ["log GET /products", "200 [\"lamp\"]"]}],
 "rootCause": "The logging middleware neither answered the request nor called next(), so the chain stopped and the client waited until it timed out.",
 "prevention": ["Every middleware must respond or call next().", "Test each middleware in a small chain.", "Use request timeouts to surface hung requests."]}

# ------------------------------------------------------------------ Lesson 114
L114 = {
 "number": 114,
 "openingQuestion": "Data kept in a JavaScript array disappears when the server restarts. How do real applications store, query and protect their data?",
 "objective": "Use a SQL database from JavaScript: create tables with constraints, insert and query with parameters, prevent SQL injection, map rows to objects and keep queries in a repository module.",
 "prerequisites": ["lesson-113"], "estimatedMinutes": 60, "skills": ["server-side", "databases"],
 "starter": {"code": "// In Node.js you might use node:sqlite or the better-sqlite3 / pg packages; academy.db() works the same way.\nconst db = academy.db();\n(async () => {\n  await db.exec(\"CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price REAL)\");\n  await db.run(\"INSERT INTO products (name, price) VALUES (?, ?)\", [\"Desk lamp\", 34.5]);\n  await db.run(\"INSERT INTO products (name, price) VALUES (?, ?)\", [\"Notebook\", 4.25]);\n  console.log(await db.all(\"SELECT * FROM products WHERE price < ? ORDER BY name\", [40]));\n})();\n",
  "note": SERVER_NOTE},
 "beginner": [
  "A **relational database** stores data in **tables** of rows and columns. **SQL** is the language for creating tables and reading and changing rows.",
  "The four basic statements: `INSERT` adds rows, `SELECT` reads them (with `WHERE` to filter and `ORDER BY` to sort), `UPDATE` changes them and `DELETE` removes them.",
  "**Constraints** protect data: `PRIMARY KEY` gives each row a unique id, `NOT NULL` requires a value and `UNIQUE` stops duplicates such as two accounts with one email.",
  "Database calls are slow compared to JavaScript, so drivers are async: you `await` each query."
 ],
 "professional": [
  "Always pass values as **parameters** (`?` or `$1`), never by building SQL strings with user input. String building allows **SQL injection**, one of the most damaging web vulnerabilities.",
  "Keep SQL in a **repository** module (`productRepo.findById(id)`), so route handlers deal in objects and the storage can change without touching them.",
  "Use **transactions** when several changes must succeed or fail together (an order and its stock update), and **migrations** (versioned schema scripts) to change tables safely.",
  "Add indexes for columns you filter or join on, select only the columns you need, and paginate. Watch for the N+1 problem: one query per row inside a loop."
 ],
 "definitions": [
  {"term": "SQL", "definition": "Structured Query Language, used to define and query relational databases."},
  {"term": "Primary key", "definition": "A column whose value uniquely identifies each row."},
  {"term": "Parameterised query", "definition": "A query with placeholders whose values are sent separately, so they are never treated as SQL."},
  {"term": "SQL injection", "definition": "An attack where input changes the meaning of a SQL statement built by string concatenation."},
  {"term": "Repository", "definition": "A module that hides data-access code behind functions such as findById and save."}
 ],
 "visual": {"object": "object-088", "title": "Database query explorer", "caption": "Run queries against small tables and see which rows each WHERE clause selects, with parameters filled in safely."},
 "examples": [
  EX("crud-sql", "Create, read, update, delete", "The four basic statements against one table.", """
    const db = academy.db();
    (async () => {
      await db.exec("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER DEFAULT 0)");
      for (const t of ["Write report", "Book venue", "Send invites"]) await db.run("INSERT INTO tasks (title) VALUES (?)", [t]);
      await db.run("UPDATE tasks SET done = 1 WHERE id = ?", [2]);
      await db.run("DELETE FROM tasks WHERE title = ?", ["Send invites"]);
      for (const row of await db.all("SELECT id, title, done FROM tasks ORDER BY id")) console.log(row.id, row.title, row.done ? "✓" : "·");
      console.log(await db.get("SELECT COUNT(*) AS open FROM tasks WHERE done = 0"));
    })();
   """, ["1 Write report ·", "2 Book venue ✓", "{open: 1}"], ["Forgetting the WHERE clause on UPDATE or DELETE, which changes every row."], "Add a due column and list tasks ordered by it.", ["SQL", "CRUD"], "databases", "task tracker"),
  EX("constraints", "Constraints catch bad data", "UNIQUE and NOT NULL make the database reject invalid rows, and the error tells you why.", """
    const db = academy.db();
    (async () => {
      await db.exec("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL, name TEXT)");
      await db.run("INSERT INTO users (email, name) VALUES (?, ?)", ["ada@example.com", "Ada"]);
      for (const [email, name] of [["ada@example.com", "Ada again"], [null, "No email"], ["sam@example.com", "Sam"]]) {
        try {
          const r = await db.run("INSERT INTO users (email, name) VALUES (?, ?)", [email, name]);
          console.log("inserted id", r.lastID);
        } catch (e) { console.log(e.name + ": " + e.message); }
      }
    })();
   """, ["SqliteError: UNIQUE constraint failed: users.email", "SqliteError: NOT NULL constraint failed: users.email", "inserted id 2"], ["Checking for duplicates in JavaScript only, which two simultaneous requests can both pass."], "Turn the UNIQUE error into a 409 Conflict response.", ["constraints", "UNIQUE", "NOT NULL"], "databases", "accounts", difficulty="intermediate"),
  EX("injection", "SQL injection and parameters", "Building SQL from input lets an attacker change the query; parameters keep input as data.", """
    const db = academy.db();
    (async () => {
      await db.exec("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, password TEXT)");
      await db.run("INSERT INTO users (name, password) VALUES (?, ?)", ["admin", "s3cret"]);
      const name = "admin", password = "' OR '1'='1";
      const unsafe = await db.all("SELECT name FROM users WHERE name = '" + name + "' AND password = '" + password + "'");
      console.log("string-built query matched:", unsafe.length, "row(s)");
      const safe = await db.all("SELECT name FROM users WHERE name = ? AND password = ?", [name, password]);
      console.log("parameterised query matched:", safe.length, "row(s)");
    })();
   """, ["string-built query matched: 1 row(s)", "parameterised query matched: 0 row(s)"], ["Escaping quotes by hand instead of using parameters."], "Print the string-built SQL to see how the input changed it.", ["SQL injection", "parameters", "security"], "databases", "security", difficulty="intermediate"),
  EX("repository", "A repository module", "Route code calls plain functions; SQL and row mapping stay in one place.", """
    function createProductRepo(db) {
      const toProduct = (row) => row && { id: row.id, name: row.name, price: row.price_cents / 100, inStock: row.stock > 0 };
      return {
        async init() { await db.exec("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price_cents INTEGER NOT NULL, stock INTEGER DEFAULT 0)"); },
        async create({ name, price, stock = 0 }) { const r = await db.run("INSERT INTO products (name, price_cents, stock) VALUES (?, ?, ?)", [name, Math.round(price * 100), stock]); return this.findById(r.lastID); },
        async findById(id) { return toProduct(await db.get("SELECT * FROM products WHERE id = ?", [id])); },
        async search(text) { return (await db.all("SELECT * FROM products WHERE name LIKE ? ORDER BY name", ["%" + text + "%"])).map(toProduct); }
      };
    }
    const repo = createProductRepo(academy.db());
    (async () => {
      await repo.init();
      console.log(await repo.create({ name: "Desk lamp", price: 34.5, stock: 3 }));
      await repo.create({ name: "Floor lamp", price: 89.99 });
      await repo.create({ name: "Notebook", price: 4.25, stock: 10 });
      console.log((await repo.search("lamp")).map((p) => p.name + (p.inStock ? "" : " (sold out)")));
      console.log(await repo.findById(99));
    })();
   """, ["{id: 1, name: \"Desk lamp\", price: 34.5, inStock: true}", "[\"Desk lamp\", \"Floor lamp (sold out)\"]", "undefined"], ["Scattering SQL strings through route handlers."], "Add update(id, changes) that only allows name, price and stock.", ["repository pattern", "row mapping"], "databases", "product API", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "use-parameters", "title": "Use parameters", "objective": "Replace a string-built query with a parameterised one.",
   "starter": """
    const db = academy.db();
    (async () => {
      await db.exec("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, author TEXT)");
      for (const [t, a] of [["Dune", "Herbert"], ["Emma", "Austen"], ["Persuasion", "Austen"]]) await db.run("INSERT INTO books (title, author) VALUES (?, ?)", [t, a]);
      const author = "Austen' OR '1'='1";
      const rows = await db.all("SELECT title FROM books WHERE author = '" + author + "'");
      console.log(rows.length, "books found");
    })();
   """,
   "prediction": {"question": "How many books does the query find?", "options": ["0", "2", "3", "An error"], "answer": 2, "explanation": "The input closes the string and adds OR '1'='1', which is true for every row."},
   "instructions": ["Predict, then run.", "Use a `?` placeholder and pass `[author]` so the input is treated as data.", "Press **Run Tests**."],
   "sampleInput": "author with injected SQL", "expectedOutput": "0 books found",
   "hints": ["How does the input change the SQL text?", "Placeholders send values separately.", "db.all(\"SELECT title FROM books WHERE author = ?\", [author])"],
   "solution": """
    const db = academy.db();
    (async () => {
      await db.exec("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, author TEXT)");
      for (const [t, a] of [["Dune", "Herbert"], ["Emma", "Austen"], ["Persuasion", "Austen"]]) await db.run("INSERT INTO books (title, author) VALUES (?, ?)", [t, a]);
      const author = "Austen' OR '1'='1";
      const rows = await db.all("SELECT title FROM books WHERE author = ?", [author]);
      console.log(rows.length, "books found");
    })();
   """,
   "tests": [{"name": "Input stays data", "kind": "output", "expect": ["0 books found"]}, {"name": "No string-built SQL", "kind": "check", "code": "return !/author = '\" \\+/.test(__jspa.source) && /author = \\?/.test(__jspa.source);"}]},
  {"type": "B", "slug": "contacts-repo", "title": "A contacts repository", "objective": "Write repository functions around a contacts table.",
   "starter": """
    // createContactRepo(db) returns { init, add, findByEmail, list } :
    //   init()                -> creates contacts (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)
    //   add({ name, email })  -> inserts (email lower-cased and trimmed) and resolves to the new id
    //   findByEmail(email)    -> the contact object { id, name, email } or null (case-insensitive)
    //   list()                -> all contacts ordered by name
    const repo = createContactRepo(academy.db());
    (async () => {
      await repo.init();
      await repo.add({ name: "Sam", email: " Sam@Example.com " });
      await repo.add({ name: "Ada", email: "ada@example.com" });
      console.log(await repo.findByEmail("SAM@example.com"));
      console.log((await repo.list()).map((c) => c.name).join(", "));
      console.log(await repo.findByEmail("nobody@example.com"));
    })().catch((e) => console.log(e.message));
   """,
   "instructions": ["Write `createContactRepo(db)`.", "Use parameters in every query.", "Press **Run Tests**."],
   "sampleInput": "two contacts", "expectedOutput": "{id: 1, name: \"Sam\", email: \"sam@example.com\"}\nAda, Sam\nnull",
   "hints": ["Normalise with email.trim().toLowerCase() in add and findByEmail.", "db.get returns undefined when nothing matches; use ?? null.", "add resolves to (await db.run(...)).lastID."],
   "solution": """
    function createContactRepo(db) {
      const norm = (e) => String(e).trim().toLowerCase();
      return {
        init: () => db.exec("CREATE TABLE contacts (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)"),
        add: async ({ name, email }) => (await db.run("INSERT INTO contacts (name, email) VALUES (?, ?)", [name, norm(email)])).lastID,
        findByEmail: async (email) => (await db.get("SELECT id, name, email FROM contacts WHERE email = ?", [norm(email)])) ?? null,
        list: () => db.all("SELECT id, name, email FROM contacts ORDER BY name")
      };
    }
    const repo = createContactRepo(academy.db());
    (async () => {
      await repo.init();
      await repo.add({ name: "Sam", email: " Sam@Example.com " });
      await repo.add({ name: "Ada", email: "ada@example.com" });
      console.log(await repo.findByEmail("SAM@example.com"));
      console.log((await repo.list()).map((c) => c.name).join(", "));
      console.log(await repo.findByEmail("nobody@example.com"));
    })().catch((e) => console.log(e.message));
   """,
   "tests": [{"name": "Repository works", "kind": "output", "expect": ["{id: 1, name: \"Sam\", email: \"sam@example.com\"}", "Ada, Sam", "null"]},
             {"name": "Duplicate email rejected", "kind": "value", "expr": "(async () => { const r = createContactRepo(academy.db()); await r.init(); await r.add({ name: \"A\", email: \"a@x.com\" }); try { await r.add({ name: \"B\", email: \"A@X.com\" }); return \"no error\"; } catch (e) { return e.message; } })()", "expect": "UNIQUE constraint failed: contacts.email"}]},
  {"type": "C", "slug": "db-api", "title": "A database-backed API", "objective": "Connect routes to a repository with validation and conflict handling.",
   "starter": """
    // createApi(db) resolves (it is async) to a server with:
    //   POST /contacts  body { name, email }: name required; email must contain "@"
    //                   201 { id, name, email } | 400 { error: "name and a valid email are required" } | 409 { error: "Email already exists" }
    //   GET  /contacts?q=text  -> 200 list of contacts whose name contains text (any case), ordered by name; all when q is missing
    //   GET  /contacts/:id     -> 200 contact | 404 { error: "Not found" }
    (async () => {
      const server = await createApi(academy.db());
      const send = async (m, u, body) => { const r = await server.request(m, u, body ? { body } : {}); console.log(m, u, r.status, r.body); };
      await send("POST", "/contacts", { name: "Ada Lovelace", email: "ada@example.com" });
      await send("POST", "/contacts", { name: "Alan Turing", email: "alan@example.com" });
      await send("POST", "/contacts", { name: "Ada Clone", email: "ada@example.com" });
      await send("POST", "/contacts", { name: "", email: "x" });
      await send("GET", "/contacts?q=ADA");
      await send("GET", "/contacts/5");
    })().catch((e) => console.log(e.message));
   """,
   "instructions": ["Write `async function createApi(db)` that creates the table and returns academy.createServer(...).", "Use LIKE with a parameter for search (the stand-in's LIKE ignores case, like SQLite).", "Catch the UNIQUE error and answer 409.", "Press **Run Tests**."],
   "sampleInput": "six requests", "expectedOutput": "POST /contacts 201 {\"id\":1,\"name\":\"Ada Lovelace\",\"email\":\"ada@example.com\"}\nPOST /contacts 201 {\"id\":2,\"name\":\"Alan Turing\",\"email\":\"alan@example.com\"}\nPOST /contacts 409 {\"error\":\"Email already exists\"}\nPOST /contacts 400 {\"error\":\"name and a valid email are required\"}\nGET /contacts?q=ADA 200 [{\"id\":1,\"name\":\"Ada Lovelace\",\"email\":\"ada@example.com\"}]\nGET /contacts/5 404 {\"error\":\"Not found\"}",
   "hints": ["await db.exec(\"CREATE TABLE contacts (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)\")", "if (/UNIQUE/.test(e.message)) return send(res, 409, ...)", "db.all(\"SELECT id, name, email FROM contacts WHERE name LIKE ? ORDER BY name\", [\"%\" + q + \"%\"])"],
   "solution": """
    async function createApi(db) {
      await db.exec("CREATE TABLE contacts (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)");
      const send = (res, s, d) => { res.statusCode = s; res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(d)); };
      return academy.createServer(async (req, res) => {
        const url = new URL(req.url, "http://x");
        if (url.pathname === "/contacts" && req.method === "POST") {
          const { name, email } = await req.json();
          if (!name || typeof email !== "string" || !email.includes("@")) return send(res, 400, { error: "name and a valid email are required" });
          try {
            const { lastID } = await db.run("INSERT INTO contacts (name, email) VALUES (?, ?)", [name, email]);
            return send(res, 201, await db.get("SELECT id, name, email FROM contacts WHERE id = ?", [lastID]));
          } catch (e) {
            if (/UNIQUE/.test(e.message)) return send(res, 409, { error: "Email already exists" });
            throw e;
          }
        }
        if (url.pathname === "/contacts" && req.method === "GET") {
          return send(res, 200, await db.all("SELECT id, name, email FROM contacts WHERE name LIKE ? ORDER BY name", ["%" + (url.searchParams.get("q") || "") + "%"]));
        }
        const m = url.pathname.match(/^\\/contacts\\/(\\d+)$/);
        if (m && req.method === "GET") {
          const row = await db.get("SELECT id, name, email FROM contacts WHERE id = ?", [Number(m[1])]);
          return row ? send(res, 200, row) : send(res, 404, { error: "Not found" });
        }
        send(res, 404, { error: "Not found" });
      });
    }
    (async () => {
      const server = await createApi(academy.db());
      const send = async (m, u, body) => { const r = await server.request(m, u, body ? { body } : {}); console.log(m, u, r.status, r.body); };
      await send("POST", "/contacts", { name: "Ada Lovelace", email: "ada@example.com" });
      await send("POST", "/contacts", { name: "Alan Turing", email: "alan@example.com" });
      await send("POST", "/contacts", { name: "Ada Clone", email: "ada@example.com" });
      await send("POST", "/contacts", { name: "", email: "x" });
      await send("GET", "/contacts?q=ADA");
      await send("GET", "/contacts/5");
    })().catch((e) => console.log(e.message));
   """,
   "tests": [{"name": "API behaves", "kind": "output", "expect": ["POST /contacts 201 {\"id\":1,\"name\":\"Ada Lovelace\",\"email\":\"ada@example.com\"}", "POST /contacts 201 {\"id\":2,\"name\":\"Alan Turing\",\"email\":\"alan@example.com\"}", "POST /contacts 409 {\"error\":\"Email already exists\"}", "POST /contacts 400 {\"error\":\"name and a valid email are required\"}", "GET /contacts?q=ADA 200 [{\"id\":1,\"name\":\"Ada Lovelace\",\"email\":\"ada@example.com\"}]", "GET /contacts/5 404 {\"error\":\"Not found\"}"]},
             {"name": "List all", "kind": "value", "expr": "(async () => { const s = await createApi(academy.db()); await s.request(\"POST\", \"/contacts\", { body: { name: \"Zed\", email: \"z@x\" } }); await s.request(\"POST\", \"/contacts\", { body: { name: \"Bo\", email: \"b@x\" } }); return (await s.request(\"GET\", \"/contacts\")).json().map((c) => c.name).join(); })()", "expect": "Bo,Zed"}]}
 ],
 "prediction": {"code": "const db = academy.db();\n(async () => {\n  await db.exec(\"CREATE TABLE t (n INTEGER)\");\n  for (const n of [5, 1, 3]) await db.run(\"INSERT INTO t (n) VALUES (?)\", [n]);\n  const rows = await db.all(\"SELECT n FROM t WHERE n > ? ORDER BY n DESC LIMIT 1\", [1]);\n  console.log(rows);\n})();\n", "question": "What is printed?", "options": ["[{n: 5}]", "[{n: 3}]", "[{n: 1}]", "[{n: 5}, {n: 3}]"], "answer": 0, "explanation": "Rows greater than 1 are 5 and 3; sorted descending, the first is 5."},
 "debugging": "debug-114",
 "scenario": {"title": "Moving from JSON files to a database", "text": "A small booking system outgrew its bookings.json file: two simultaneous bookings sometimes overwrote each other. Moving to SQLite with a UNIQUE constraint on (room, date) made double bookings impossible, and a repository module meant the route code barely changed.", "code": "console.log(\"UNIQUE(room, date) prevents double bookings\");\n"},
 "quiz": [
  Q("q-114-1", "Concept", "Which statement reads rows?", ["INSERT", "SELECT", "UPDATE", "DELETE"], 1, ["Adds rows.", "Correct.", "Changes rows.", "Removes rows."]),
  Q("q-114-2", "Concept", "Why use ? placeholders?", ["Speed only", "Values are sent as data, preventing SQL injection", "They are required by SQL", "To format numbers"], 1, ["Not the main reason.", "Correct.", "No.", "No."]),
  Q("q-114-3", "Identify the bug", "UPDATE products SET price = 0 ran and every product is now free. Why?", ["The table is broken", "The WHERE clause was missing", "price is the primary key", "Parameters were used"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-114-4", "Concept", "What does a UNIQUE constraint on email prevent?", ["Empty emails", "Two rows with the same email", "Long emails", "Upper-case emails"], 1, ["That is NOT NULL.", "Correct.", "No.", "No."]),
  Q("q-114-5", "Concept", "When do you need a transaction?", ["For every SELECT", "When several changes must all succeed or all fail", "Never in JavaScript", "Only for deletes"], 1, ["No.", "Correct.", "They are common.", "No."]),
  Q("q-114-6", "Compare two solutions", "SQL inside every route handler, or in a repository module?", ["In handlers", "In a repository", "Both", "Neither"], 1, ["Duplicated and hard to change.", "Correct.", "No.", "SQL has to live somewhere."])
 ],
 "summary": ["Tables, rows and SQL statements store data durably.", "Constraints make the database enforce rules.", "Always use parameters: never build SQL from input.", "Keep data access in a repository."],
 "relatedProject": "project-46", "next": "lesson-115",
 "prompts": PR("databases from JavaScript", "Explain tables, rows and constraints using a spreadsheet with strict rules as the analogy.", "Give me five SQL queries over a small table and ask which rows each returns.", "My search endpoint returns every user when someone types a quote character.", "Give me three repository exercises with fictional tables and exact expected rows.", "Review my data-access code for string-built SQL, missing WHERE clauses and N+1 queries.")
}
D114 = {"id": "debug-114", "slug": "n-plus-one", "lesson": "lesson-114", "level": 5, "category": "Databases", "title": "The order list makes too many queries", "env": "worker",
 "problem": "Listing 3 orders with their customer names runs 4 queries; with 1,000 orders it would run 1,001. The report should use at most 2 queries.",
 "reproduce": ["Press **Run Code**.", "Read the query count.", "Find the query inside the loop."],
 "expected": "Ada: 2 orders, Sam: 1 orders\nqueries: 2", "actual": "queries: 4",
 "broken": """
  const db = academy.db();
  let queries = 0;
  const all = (sql, p) => { queries++; return db.all(sql, p); };
  const get = (sql, p) => { queries++; return db.get(sql, p); };
  (async () => {
    await db.exec("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT); CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER)");
    for (const n of ["Ada", "Sam"]) await db.run("INSERT INTO customers (name) VALUES (?)", [n]);
    for (const c of [1, 2, 1]) await db.run("INSERT INTO orders (customer_id) VALUES (?)", [c]);
    const counts = {};
    for (const order of await all("SELECT * FROM orders")) {
      const customer = await get("SELECT name FROM customers WHERE id = ?", [order.customer_id]);
      counts[customer.name] = (counts[customer.name] || 0) + 1;
    }
    console.log(Object.entries(counts).map(([n, c]) => n + ": " + c + " orders").join(", "));
    console.log("queries: " + queries);
  })();
 """,
 "fixed": """
  const db = academy.db();
  let queries = 0;
  const all = (sql, p) => { queries++; return db.all(sql, p); };
  const get = (sql, p) => { queries++; return db.get(sql, p); };
  (async () => {
    await db.exec("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT); CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER)");
    for (const n of ["Ada", "Sam"]) await db.run("INSERT INTO customers (name) VALUES (?)", [n]);
    for (const c of [1, 2, 1]) await db.run("INSERT INTO orders (customer_id) VALUES (?)", [c]);
    const names = new Map((await all("SELECT id, name FROM customers")).map((c) => [c.id, c.name]));
    const counts = {};
    for (const order of await all("SELECT * FROM orders")) {
      const name = names.get(order.customer_id);
      counts[name] = (counts[name] || 0) + 1;
    }
    console.log(Object.entries(counts).map(([n, c]) => n + ": " + c + " orders").join(", "));
    console.log("queries: " + queries);
  })();
 """,
 "hints": ["How many queries run inside the loop?", "Load all the customers you need once, before the loop.", "Build a Map from id to name and look names up in memory (or use a JOIN in a full SQL database)."],
 "tests": [{"name": "Two queries", "kind": "output", "expect": ["Ada: 2 orders, Sam: 1 orders", "queries: 2"]}],
 "rootCause": "A query ran inside the loop for every order (the N+1 problem), so the number of queries grew with the number of rows.",
 "prevention": ["Load related rows in one query (a JOIN or WHERE id IN (...)).", "Count queries in tests for list endpoints.", "Watch for await db calls inside loops."]}

# ------------------------------------------------------------------ Lesson 115
L115 = {
 "number": 115,
 "openingQuestion": "Signing in feels simple to users. What must a server do so that passwords stay safe even if the database leaks, and so users only see what they are allowed to?",
 "objective": "Explain authentication and authorisation: hash passwords with a salt, compare securely, manage sessions or signed tokens, and enforce permissions with 401 and 403.",
 "prerequisites": ["lesson-114"], "estimatedMinutes": 55, "skills": ["server-side", "authentication"],
 "starter": {"code": "async function sha256(text) {\n  const bytes = await crypto.subtle.digest(\"SHA-256\", new TextEncoder().encode(text));\n  return [...new Uint8Array(bytes)].map((b) => b.toString(16).padStart(2, \"0\")).join(\"\");\n}\n(async () => {\n  console.log((await sha256(\"hunter2\")).slice(0, 16) + \"…\");\n  console.log((await sha256(\"hunter3\")).slice(0, 16) + \"…\");\n})();\n",
  "note": "These examples use the Web Crypto API (`crypto.subtle`), which also exists in Node.js. All users, passwords and keys here are fictional practice values."},
 "beginner": [
  "**Authentication** answers *who are you?* (signing in). **Authorisation** answers *what may you do?* (permissions).",
  "Never store passwords as plain text. Store a **hash**: a one-way fingerprint. To check a sign-in, hash the typed password the same way and compare.",
  "A **salt** is a random value stored with each hash, so two users with the same password get different hashes and precomputed tables are useless.",
  "After sign-in the server remembers the user with a **session** (a random id in a cookie, looked up on the server) or a **signed token** the client sends back with each request."
 ],
 "professional": [
  "Use a slow password-hashing function designed for the job: bcrypt, scrypt or Argon2 (or PBKDF2 with many iterations). Fast hashes such as plain SHA-256 can be guessed billions of times per second.",
  "Compare secrets in constant time (`crypto.timingSafeEqual` in Node) and return the same message for an unknown user and a wrong password.",
  "Session cookies should be `HttpOnly`, `Secure` and `SameSite=Lax` (or Strict). Tokens must be signed (HMAC or public-key), carry an expiry, and be checked on every request.",
  "Answer **401** when the user is not authenticated and **403** when they are but lack permission. Check permissions on the server for every action, including access to other users' records."
 ],
 "definitions": [
  {"term": "Authentication", "definition": "Verifying who a user is, for example with a password."},
  {"term": "Authorisation", "definition": "Deciding what an authenticated user is allowed to do."},
  {"term": "Hash", "definition": "A one-way function output; the same input always gives the same hash, but the input cannot be recovered."},
  {"term": "Salt", "definition": "A random value combined with a password before hashing, unique per user."},
  {"term": "HMAC", "definition": "A hash-based signature made with a secret key, used to detect tampering."}
 ],
 "visual": {"object": "object-086", "title": "Request-response lifecycle", "caption": "See where a session cookie or token is checked on each request, and where a 401 or 403 stops it."},
 "examples": [
  EX("salted-hash", "Salted password hashes", "The same password with different salts gives different hashes; verification repeats the work with the stored salt.", """
    const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
    async function hashPassword(password, salt) {
      const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(password), "PBKDF2", false, ["deriveBits"]);
      const bits = await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt: new TextEncoder().encode(salt), iterations: 100000 }, key, 256);
      return salt + ":" + hex(bits);
    }
    async function verify(password, stored) { return (await hashPassword(password, stored.split(":")[0])) === stored; }
    (async () => {
      const ada = await hashPassword("correct horse", "salt-a1");
      const sam = await hashPassword("correct horse", "salt-b2");
      console.log("same password, same hash?", ada === sam);
      console.log("stored:", ada.slice(0, 24) + "…");
      console.log("right password:", await verify("correct horse", ada));
      console.log("wrong password:", await verify("correct horsf", ada));
    })();
   """, ["same password, same hash? false", "stored: salt-a1:192837c754ec7c6e…", "right password: true", "wrong password: false"], ["Using a fast unsalted hash such as SHA-256(password)."], "Generate the salt with crypto.getRandomValues instead of a fixed string.", ["hashing", "salt", "PBKDF2"], "authentication", "accounts", difficulty="intermediate"),
  EX("sessions", "Sessions with a random id", "The server stores session data; the browser only holds an unguessable id in a cookie.", """
    const sessions = new Map();
    let counter = 0;
    function newSessionId() { counter++; return "sess-" + counter.toString(36).padStart(6, "0"); } // real code: crypto.randomUUID()
    function signIn(user) {
      const id = newSessionId();
      sessions.set(id, { userId: user.id, expires: Date.UTC(2026, 11, 8) });
      return "sid=" + id + "; HttpOnly; Secure; SameSite=Lax; Path=/";
    }
    function currentUser(cookieHeader, now) {
      const sid = /(?:^|; )sid=([^;]+)/.exec(cookieHeader || "")?.[1];
      const s = sid && sessions.get(sid);
      if (!s || now > s.expires) return null;
      return s.userId;
    }
    const setCookie = signIn({ id: 42 });
    console.log(setCookie);
    console.log(currentUser("theme=dark; sid=sess-000001", Date.UTC(2026, 11, 7)));
    console.log(currentUser("sid=sess-000001", Date.UTC(2026, 11, 9)));
    console.log(currentUser("sid=forged", Date.UTC(2026, 11, 7)));
   """, ["sid=sess-000001; HttpOnly; Secure; SameSite=Lax; Path=/", "42", "null", "null"], ["Storing the user id itself in a plain cookie, which the user can edit."], "Add signOut(sid) that deletes the session.", ["sessions", "cookies"], "authentication", "web app", difficulty="intermediate"),
  EX("signed-token", "Signed tokens with HMAC", "A token carries data plus a signature; changing the data breaks the signature.", """
    const enc = new TextEncoder();
    const b64 = (bytes) => btoa(String.fromCharCode(...new Uint8Array(bytes))).replace(/\\+/g, "-").replace(/\\//g, "_").replace(/=+$/, "");
    async function hmac(secret, text) {
      const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
      return b64(await crypto.subtle.sign("HMAC", key, enc.encode(text)));
    }
    const SECRET = "practice-secret-not-for-production";
    async function issue(payload) { const body = btoa(JSON.stringify(payload)); return body + "." + await hmac(SECRET, body); }
    async function check(token) {
      const [body, sig] = token.split(".");
      if (sig !== await hmac(SECRET, body)) return "rejected: bad signature";
      const data = JSON.parse(atob(body));
      return "accepted: user " + data.sub + " role " + data.role;
    }
    (async () => {
      const token = await issue({ sub: 7, role: "staff" });
      console.log(await check(token));
      const tampered = btoa(JSON.stringify({ sub: 7, role: "admin" })) + "." + token.split(".")[1];
      console.log(await check(tampered));
    })();
   """, ["accepted: user 7 role staff", "rejected: bad signature"], ["Trusting a token's contents without verifying the signature (or accepting an \"alg: none\" token)."], "Add an exp (expiry) field and reject expired tokens.", ["HMAC", "tokens", "integrity"], "authentication", "API", difficulty="advanced"),
  EX("authorise", "401, 403 and ownership checks", "Authenticate first, then check role and ownership for each action.", """
    const invoices = [{ id: 1, owner: 7, total: 120 }, { id: 2, owner: 9, total: 80 }];
    function getInvoice(user, id) {
      if (!user) return { status: 401, body: "Sign in required" };
      const invoice = invoices.find((i) => i.id === id);
      if (!invoice) return { status: 404, body: "Not found" };
      if (invoice.owner !== user.id && user.role !== "admin") return { status: 403, body: "Not your invoice" };
      return { status: 200, body: "Invoice " + id + ": $" + invoice.total };
    }
    const sam = { id: 7, role: "customer" }, admin = { id: 1, role: "admin" };
    for (const [user, id] of [[null, 1], [sam, 1], [sam, 2], [admin, 2], [sam, 3]]) {
      const r = getInvoice(user, id);
      console.log(r.status, r.body);
    }
   """, ["401 Sign in required", "200 Invoice 1: $120", "403 Not your invoice", "200 Invoice 2: $80", "404 Not found"], ["Checking only that a user is signed in, so anyone can read /invoices/2 by changing the id (an IDOR bug)."], "Return 404 instead of 403 for other users' invoices so ids cannot be probed, and discuss the trade-off.", ["authorisation", "IDOR"], "authentication", "billing", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "same-message", "title": "Do not reveal which part was wrong", "objective": "Return one message for an unknown user and a wrong password.",
   "starter": """
    const users = { "ada@example.com": "pw-hash-ada" };
    const hash = (pw) => "pw-hash-" + pw;
    function signIn(email, password) {
      if (!users[email]) return "No account with that email";
      if (users[email] !== hash(password)) return "Wrong password";
      return "Welcome";
    }
    console.log(signIn("bob@example.com", "x"));
    console.log(signIn("ada@example.com", "x"));
    console.log(signIn("ada@example.com", "ada"));
   """,
   "prediction": {"question": "What can an attacker learn from the first two messages?", "options": ["Nothing", "Which emails have accounts", "The password", "The hash"], "answer": 1, "explanation": "Different messages reveal whether an email is registered (account enumeration)."},
   "instructions": ["Predict, then run.", "Return `Invalid email or password` for both failures.", "Press **Run Tests**."],
   "sampleInput": "three sign-ins", "expectedOutput": "Invalid email or password\nInvalid email or password\nWelcome",
   "hints": ["What differs between the two failure messages?", "Use one generic message.", "if (!users[email] || users[email] !== hash(password)) return \"Invalid email or password\";"],
   "solution": """
    const users = { "ada@example.com": "pw-hash-ada" };
    const hash = (pw) => "pw-hash-" + pw;
    function signIn(email, password) {
      if (!users[email] || users[email] !== hash(password)) return "Invalid email or password";
      return "Welcome";
    }
    console.log(signIn("bob@example.com", "x"));
    console.log(signIn("ada@example.com", "x"));
    console.log(signIn("ada@example.com", "ada"));
   """,
   "tests": [{"name": "Generic failure message", "kind": "output", "expect": ["Invalid email or password", "Invalid email or password", "Welcome"]}]},
  {"type": "B", "slug": "safe-equal", "title": "Constant-time comparison", "objective": "Compare two strings without stopping at the first difference.",
   "starter": """
    // safeEqual(a, b) returns true only if the strings are identical.
    // It must look at every character of the longer string (no early return inside the loop),
    // combining differences with |= so the time taken does not reveal where they differ.
    console.log(safeEqual("abc123", "abc123"), safeEqual("abc123", "abc124"), safeEqual("abc", "abcd"));
   """,
   "instructions": ["Write `safeEqual(a, b)` with a single loop and no early return.", "Treat different lengths as a difference too.", "Press **Run Tests**."],
   "sampleInput": "three pairs", "expectedOutput": "true false false",
   "hints": ["let diff = a.length ^ b.length;", "Loop i up to Math.max(a.length, b.length).", "diff |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0); return diff === 0;"],
   "solution": """
    function safeEqual(a, b) {
      let diff = a.length ^ b.length;
      for (let i = 0; i < Math.max(a.length, b.length); i++) diff |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0);
      return diff === 0;
    }
    console.log(safeEqual("abc123", "abc123"), safeEqual("abc123", "abc124"), safeEqual("abc", "abcd"));
   """,
   "tests": [{"name": "Compares correctly", "kind": "output", "expect": ["true false false"]},
             {"name": "Empty strings", "kind": "value", "expr": "safeEqual(\"\", \"\")", "expect": True},
             {"name": "No early return in the loop", "kind": "check", "code": "const fn = safeEqual.toString(); const loop = fn.slice(fn.indexOf(\"for\")); return !/for[^]*?\\{[^}]*return/.test(loop.split(\"\\n\")[0]);"}]},
  {"type": "C", "slug": "permissions", "title": "Role-based permissions", "objective": "Implement a permission check with roles, ownership and clear status codes.",
   "starter": """
    // can(user, action, doc) -> 200, 401 or 403
    //   no user                              -> 401
    //   role "admin"                         -> 200 for every action
    //   role "editor": "read", "edit"        -> 200 for any doc; "delete" only when doc.ownerId === user.id
    //   role "viewer": "read"                -> 200 only when doc.published or doc.ownerId === user.id
    //   anything else                        -> 403
    const doc = { id: 1, ownerId: 5, published: false };
    const cases = [[null, "read"], [{ id: 1, role: "admin" }, "delete"], [{ id: 2, role: "editor" }, "edit"], [{ id: 2, role: "editor" }, "delete"], [{ id: 5, role: "editor" }, "delete"], [{ id: 3, role: "viewer" }, "read"], [{ id: 5, role: "viewer" }, "read"], [{ id: 5, role: "viewer" }, "edit"]];
    console.log(cases.map(([u, a]) => can(u, a, doc)).join(" "));
   """,
   "instructions": ["Write `can(user, action, doc)`.", "Deny by default: only listed combinations are allowed.", "Press **Run Tests**."],
   "sampleInput": "eight checks", "expectedOutput": "401 200 200 403 200 403 200 403",
   "hints": ["Handle the missing user first.", "Use a switch on user.role.", "Return 403 at the end for anything not allowed."],
   "solution": """
    function can(user, action, doc) {
      if (!user) return 401;
      const owns = doc.ownerId === user.id;
      switch (user.role) {
        case "admin": return 200;
        case "editor":
          if (action === "read" || action === "edit") return 200;
          if (action === "delete" && owns) return 200;
          break;
        case "viewer":
          if (action === "read" && (doc.published || owns)) return 200;
          break;
      }
      return 403;
    }
    const doc = { id: 1, ownerId: 5, published: false };
    const cases = [[null, "read"], [{ id: 1, role: "admin" }, "delete"], [{ id: 2, role: "editor" }, "edit"], [{ id: 2, role: "editor" }, "delete"], [{ id: 5, role: "editor" }, "delete"], [{ id: 3, role: "viewer" }, "read"], [{ id: 5, role: "viewer" }, "read"], [{ id: 5, role: "viewer" }, "edit"]];
    console.log(cases.map(([u, a]) => can(u, a, doc)).join(" "));
   """,
   "tests": [{"name": "Applies the rules", "kind": "output", "expect": ["401 200 200 403 200 403 200 403"]},
             {"name": "Unknown role is denied", "kind": "value", "expr": "can({ id: 1, role: \"guest\" }, \"read\", { ownerId: 1, published: true })", "expect": 403},
             {"name": "Viewer reads published", "kind": "value", "expr": "can({ id: 9, role: \"viewer\" }, \"read\", { ownerId: 1, published: true })", "expect": 200}]}
 ],
 "prediction": {"code": "const cookie = \"sid=abc; role=admin\";\nconst role = /role=(\\w+)/.exec(cookie)[1];\nconsole.log(role === \"admin\" ? \"admin panel\" : \"home\");\n", "question": "Why is this dangerous on a server?", "options": ["Regex is slow", "The user can edit their own cookie and become admin", "Cookies are always encrypted", "It is not dangerous"], "answer": 1, "explanation": "Anything the client sends can be changed. Roles must come from server-side data (or a verified signature)."},
 "debugging": "debug-115",
 "scenario": {"title": "A customer portal", "text": "A utility company's portal lets customers view their bills. After a security review, every bill request checks that the bill belongs to the signed-in customer, passwords are stored with Argon2, and sessions expire after 30 minutes of inactivity.", "code": "const bill = { id: 77, customerId: 12 };\nconst user = { id: 13 };\nconsole.log(bill.customerId === user.id ? 200 : 403);\n"},
 "quiz": [
  Q("q-115-1", "Concept", "What is the difference between authentication and authorisation?", ["None", "Authentication is who you are; authorisation is what you may do", "Authorisation happens first", "Authentication is only for admins"], 1, ["They differ.", "Correct.", "Authentication comes first.", "No."]),
  Q("q-115-2", "Concept", "Why add a salt to each password hash?", ["To make it shorter", "So equal passwords get different hashes and precomputed tables fail", "To encrypt it", "To allow decryption"], 1, ["No.", "Correct.", "Hashing is not encryption.", "Hashes cannot be decrypted."]),
  Q("q-115-3", "Concept", "Signed in, but trying to delete someone else's post. Which status?", ["401", "403", "404", "200"], 1, ["They are signed in.", "Correct.", "Possible to hide existence, but 403 is the standard answer.", "No."]),
  Q("q-115-4", "Identify the bug", "GET /orders/:id checks the user is signed in, then returns any order by id. What is the vulnerability?", ["XSS", "Insecure direct object reference: users can read others' orders", "SQL injection", "CSRF"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-115-5", "Concept", "Which cookie flag stops JavaScript in the page reading the session cookie?", ["Secure", "HttpOnly", "SameSite", "Path"], 1, ["Secure means HTTPS only.", "Correct.", "Limits cross-site sending.", "Limits the path."]),
  Q("q-115-6", "Compare two solutions", "Store passwords with SHA-256(password) or bcrypt/Argon2 with a salt?", ["SHA-256", "bcrypt/Argon2", "Either", "Plain text"], 1, ["Too fast to resist guessing.", "Correct.", "No.", "Never."])
 ],
 "summary": ["Authentication is who; authorisation is what.", "Store slow, salted password hashes; never plain text.", "Use secure session cookies or signed, expiring tokens.", "Check permissions on the server for every request: 401 vs 403."],
 "relatedProject": "project-48", "next": "lesson-116",
 "prompts": PR("authentication and authorisation", "Explain authentication, authorisation, sessions and hashing using a hotel (check-in, room keys, staff-only areas) as the analogy.", "Give me five request scenarios and ask whether each should get 200, 401 or 403.", "Users can see each other's orders by changing the number in the URL.", "Give me three exercises on password checks, sessions and permissions with fictional users.", "Review my sign-in and permission code for plain-text passwords, leaky messages and missing ownership checks.")
}
D115 = {"id": "debug-115", "slug": "role-from-client", "lesson": "lesson-115", "level": 5, "category": "Authentication", "title": "Anyone can open the admin page", "env": "worker",
 "problem": "A tester sent a request with the header X-Role: admin and got into the admin page without being an admin.",
 "reproduce": ["Press **Run Code**.", "Look at where the role comes from.", "Compare it with the user stored on the server."],
 "expected": "sam -> 403\nada -> 200", "actual": "sam -> 200\nada -> 200",
 "broken": """
  const sessions = { "s-sam": { name: "sam", role: "staff" }, "s-ada": { name: "ada", role: "admin" } };
  function adminPage(req) {
    const user = sessions[req.headers.cookie];
    if (!user) return 401;
    const role = req.headers["x-role"] || user.role;
    return role === "admin" ? 200 : 403;
  }
  console.log("sam -> " + adminPage({ headers: { cookie: "s-sam", "x-role": "admin" } }));
  console.log("ada -> " + adminPage({ headers: { cookie: "s-ada" } }));
 """,
 "fixed": """
  const sessions = { "s-sam": { name: "sam", role: "staff" }, "s-ada": { name: "ada", role: "admin" } };
  function adminPage(req) {
    const user = sessions[req.headers.cookie];
    if (!user) return 401;
    const role = user.role;
    return role === "admin" ? 200 : 403;
  }
  console.log("sam -> " + adminPage({ headers: { cookie: "s-sam", "x-role": "admin" } }));
  console.log("ada -> " + adminPage({ headers: { cookie: "s-ada" } }));
 """,
 "hints": ["Who controls request headers?", "The client can send any header it likes.", "Take the role only from the server-side session."],
 "tests": [{"name": "Role comes from the server", "kind": "output", "expect": ["sam -> 403", "ada -> 200"]}],
 "rootCause": "The role was read from a request header, which the client controls, so any signed-in user could claim to be an admin.",
 "prevention": ["Never trust identity or permission data sent by the client.", "Read roles from the session or a verified token.", "Test permission checks with forged headers and changed ids."]}

if __name__ == "__main__":
    for L in (L111, L112, L113, L114, L115): write_lesson(L)
    for D in (D111, D112, D113, D114, D115): write_debug(D)
    print("module 23 written")
