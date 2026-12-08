"""Module 17 · APIs and Network Communication (Lessons 81–85). Requests go to the academy's practice API
(https://api.example.com), which the code runner answers with fictional data."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

API_NOTE = "Requests to https://api.example.com are answered by the academy's practice API with fictional data, so they work offline and never reach a real server."

# ------------------------------------------------------------------ Lesson 81
L81 = {
 "number": 81,
 "openingQuestion": "When a page shows \"404 Not Found\" or a form says \"Saved\", what actually travelled between the browser and the server?",
 "objective": "Describe HTTP requests and responses: URLs, methods, headers, bodies and status codes, and read them from a fetch Response.",
 "prerequisites": ["lesson-079", "lesson-069"], "estimatedMinutes": 45, "skills": ["http", "networking"],
 "starter": {"code": "const res = await fetch(\"https://api.example.com/products/2\");\nconsole.log(res.status, res.statusText, res.ok);\nconsole.log(res.headers.get(\"content-type\"));\nconsole.log(await res.text());\n",
  "note": API_NOTE},
 "beginner": [
  "**HTTP** is the language browsers and servers use. The browser sends a **request**; the server sends back a **response**.",
  "A request has a **method** (what to do: `GET` reads, `POST` creates, `PATCH`/`PUT` change, `DELETE` removes), a **URL** (which resource), **headers** (extra information) and sometimes a **body** (data).",
  "A response has a **status code**, headers and a body. 2xx means success, 3xx redirection, 4xx a problem with the request (404 not found), 5xx a problem on the server.",
  "In JavaScript, `fetch(url)` sends a request and gives you a `Response` object with `status`, `ok` (true for 200 to 299), `headers` and methods to read the body."
 ],
 "professional": [
  "`new URL(text)` splits an address into protocol, host, pathname, search (query string) and hash, and builds URLs safely without string surgery.",
  "GET, PUT and DELETE are **idempotent**: repeating them has the same effect as doing them once. POST is not, which matters for retries (Lesson 85).",
  "Headers are case-insensitive. `Content-Type` describes the body (`application/json`), `Accept` says what the client wants back, and `Authorization` carries credentials.",
  "Browsers enforce CORS: a page can only read responses from another origin if that server allows it. The practice API avoids this; real APIs document their CORS rules."
 ],
 "definitions": [
  {"term": "HTTP request", "definition": "A message from client to server with a method, URL, headers and an optional body."},
  {"term": "HTTP response", "definition": "The server's answer, with a status code, headers and a body."},
  {"term": "Status code", "definition": "A three-digit number describing the result, such as 200 OK, 404 Not Found or 500 Internal Server Error."},
  {"term": "HTTP method", "definition": "The action requested: GET, POST, PUT, PATCH, DELETE and others."},
  {"term": "Header", "definition": "A name and value pair carrying extra information about a request or response."}
 ],
 "visual": {"object": "object-065", "title": "HTTP response explorer", "caption": "Send requests to the practice API and inspect each response's status, headers and body."},
 "examples": [
  EX("url-parts", "The parts of a URL", "The URL constructor splits an address into named parts.", """
    const url = new URL("https://api.example.com/products?category=office&sort=price#top");
    console.log("protocol:", url.protocol);
    console.log("host:", url.host);
    console.log("path:", url.pathname);
    console.log("query:", url.search);
    console.log("category:", url.searchParams.get("category"));
    console.log("hash:", url.hash);
   """, ["protocol: https:", "host: api.example.com", "path: /products", "query: ?category=office&sort=price", "category: office", "hash: #top"], ["Cutting URLs apart with split(\"?\"), which breaks on unusual input."], "Change the URL and read the sort parameter.", ["URL", "query string"], "HTTP", "API client"),
  EX("response", "Reading a response", "status, ok, headers and the body are all on the Response object.", """
    const res = await fetch("https://api.example.com/products/1");
    console.log("status:", res.status, res.statusText);
    console.log("ok:", res.ok);
    console.log("type:", res.headers.get("Content-Type"));
    const product = await res.json();
    console.log("body:", product.name, product.price);
   """, ["status: 200 OK", "ok: true", "type: application/json; charset=utf-8", "body: Desk lamp 24.99"], ["Reading the body twice: the second read throws because a body can only be consumed once."], "Request /products/99 and compare the status.", ["Response", "status", "headers"], "HTTP", "product page"),
  EX("status-classes", "Status code families", "The first digit tells you what kind of answer it is.", """
    function describe(status) {
      if (status >= 200 && status < 300) return "success";
      if (status >= 300 && status < 400) return "redirect";
      if (status >= 400 && status < 500) return "client error";
      if (status >= 500) return "server error";
      return "informational";
    }
    for (const code of [200, 201, 404, 422, 503]) {
      const res = await fetch("https://api.example.com/status/" + code);
      console.log(code, res.statusText, "-", describe(res.status), "- ok:", res.ok);
    }
   """, ["200 OK - success - ok: true", "201 Created - success - ok: true", "404 Not Found - client error - ok: false", "422 Unprocessable Content - client error - ok: false", "503 Service Unavailable - server error - ok: false"], ["Treating only 200 as success, so 201 Created looks like a failure."], "Add 401 and 500 to the list.", ["status codes", "res.ok"], "HTTP", "API monitor", difficulty="intermediate"),
  EX("methods", "Methods on one resource", "GET reads, POST creates, PATCH changes and DELETE removes; the status tells you what happened.", """
    const api = "https://api.example.com/todos";
    const json = { "Content-Type": "application/json" };
    let res = await fetch(api);
    console.log("GET", res.status, (await res.json()).length, "todos");
    res = await fetch(api, { method: "POST", headers: json, body: JSON.stringify({ title: "Learn HTTP" }) });
    const created = await res.json();
    console.log("POST", res.status, created.id, res.headers.get("Location"));
    res = await fetch(api + "/" + created.id, { method: "PATCH", headers: json, body: JSON.stringify({ done: true }) });
    console.log("PATCH", res.status, (await res.json()).done);
    res = await fetch(api + "/" + created.id, { method: "DELETE" });
    console.log("DELETE", res.status);
   """, ["GET 200 3 todos", "POST 201 4 /todos/4", "PATCH 200 true", "DELETE 204"], ["Using GET with a body, which fetch refuses."], "GET the deleted todo and check the status.", ["methods", "REST"], "HTTP", "task manager", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "created-is-success", "title": "A new todo is reported as an error", "objective": "Use res.ok to detect success.",
   "starter": """
    const res = await fetch("https://api.example.com/todos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title: "Water plants" })
    });
    if (res.status !== 200) console.log("Error: status " + res.status);
    else console.log("Created!");
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Created!", "Error: status 201", "Error: status 200", "It throws"], "answer": 1, "explanation": "Creating a resource returns 201 Created, which the check treats as an error."},
   "instructions": ["Predict, then run.", "Fix the success check so any 2xx status counts as success.", "Press **Run Tests**."],
   "sampleInput": "POST /todos", "expectedOutput": "Created!",
   "hints": ["Which statuses mean success?", "All of 200 to 299.", "Use if (!res.ok)."],
   "solution": """
    const res = await fetch("https://api.example.com/todos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title: "Water plants" })
    });
    if (!res.ok) console.log("Error: status " + res.status);
    else console.log("Created!");
   """,
   "tests": [{"name": "Prints Created!", "kind": "output", "expect": ["Created!"]}, {"name": "Uses res.ok", "kind": "check", "code": "return /\\.ok\\b/.test(__jspa.source)", "expectText": "res.ok is used"}]},
  {"type": "B", "slug": "describe-url", "title": "Describe a request", "objective": "Read URL parts with the URL API.",
   "starter": """
    // describeRequest(method, address) returns a string like
    // "GET /products (2 params: category, sort) on api.example.com"
    // Use new URL(address) and its searchParams.
    function describeRequest(method, address) {
      // TODO
    }
    console.log(describeRequest("GET", "https://api.example.com/products?category=home&sort=price"));
    console.log(describeRequest("DELETE", "https://api.example.com/todos/3"));
   """,
   "instructions": ["Complete `describeRequest(method, address)`.", "Use `url.pathname`, `url.host` and the parameter names from `url.searchParams.keys()`.", "With no parameters, print `(0 params)`. Press **Run Tests**."],
   "sampleInput": "two addresses", "expectedOutput": "GET /products (2 params: category, sort) on api.example.com\nDELETE /todos/3 (0 params) on api.example.com",
   "hints": ["const url = new URL(address);", "const names = [...url.searchParams.keys()];", "names.length ? \"(\" + names.length + \" params: \" + names.join(\", \") + \")\" : \"(0 params)\""],
   "solution": """
    function describeRequest(method, address) {
      const url = new URL(address);
      const names = [...url.searchParams.keys()];
      const params = names.length ? "(" + names.length + " params: " + names.join(", ") + ")" : "(0 params)";
      return method + " " + url.pathname + " " + params + " on " + url.host;
    }
    console.log(describeRequest("GET", "https://api.example.com/products?category=home&sort=price"));
    console.log(describeRequest("DELETE", "https://api.example.com/todos/3"));
   """,
   "tests": [{"name": "Prints both descriptions", "kind": "output", "expect": ["GET /products (2 params: category, sort) on api.example.com", "DELETE /todos/3 (0 params) on api.example.com"]}, {"name": "One parameter", "kind": "value", "expr": "describeRequest(\"GET\", \"https://api.example.com/weather?city=Oslo\")", "expect": "GET /weather (1 params: city) on api.example.com"}]},
  {"type": "C", "slug": "status-report", "title": "An API health report", "objective": "Send requests and summarise responses.",
   "starter": """
    // checkEndpoints(paths): request each path on https://api.example.com (in order)
    // and return lines like "/products/1 -> 200 OK".
    // Then print the lines and a final "2 of 4 succeeded".
    const paths = ["/products/1", "/products/99", "/weather", "/users"];
   """,
   "instructions": ["Write `checkEndpoints(paths)` as an async function returning an array of `path -> status statusText` lines.", "Print each line, then `<n> of <total> succeeded` counting `res.ok`.", "Press **Run Tests**."],
   "sampleInput": "four paths", "expectedOutput": "/products/1 -> 200 OK\n/products/99 -> 404 Not Found\n/weather -> 400 Bad Request\n/users -> 200 OK\n2 of 4 succeeded",
   "hints": ["for (const path of paths) { const res = await fetch(\"https://api.example.com\" + path); ... }", "Keep a count of res.ok responses.", "Return { lines, ok } or count from the lines."],
   "solution": """
    const paths = ["/products/1", "/products/99", "/weather", "/users"];
    async function checkEndpoints(list) {
      const lines = [];
      for (const path of list) {
        const res = await fetch("https://api.example.com" + path);
        lines.push({ text: path + " -> " + res.status + " " + res.statusText, ok: res.ok });
      }
      return lines;
    }
    const results = await checkEndpoints(paths);
    for (const r of results) console.log(r.text);
    console.log(results.filter((r) => r.ok).length + " of " + results.length + " succeeded");
   """,
   "tests": [{"name": "Prints the report", "kind": "output", "expect": ["/products/1 -> 200 OK", "/products/99 -> 404 Not Found", "/weather -> 400 Bad Request", "/users -> 200 OK", "2 of 4 succeeded"]}, {"name": "checkEndpoints is async", "kind": "value", "expr": "checkEndpoints([]) instanceof Promise", "expect": True}]}
 ],
 "prediction": {"code": "const res = await fetch(\"https://api.example.com/products/99\");\nconsole.log(res.ok, res.status);\n", "question": "What is printed?", "options": ["It throws a 404 error", "false 404", "true 404", "undefined undefined"], "answer": 1, "explanation": "fetch only rejects when the request cannot be made at all. A 404 is a normal response with ok set to false."},
 "debugging": "debug-081",
 "scenario": {"title": "Reading an API's documentation", "text": "A developer joining a team reads the orders API documentation: GET /orders/:id reads an order, POST /orders creates one and returns 201 with a Location header, and 422 means a validation error. Knowing the methods and status codes tells them exactly how to call it and what to expect back.", "code": "const r = await fetch(\"https://api.example.com/orders\", { method: \"GET\" });\nconsole.log(r.status, (await r.json()).error);\n"},
 "quiz": [
  Q("q-081-1", "Concept", "Which method is used to read a resource?", ["POST", "GET", "DELETE", "PATCH"], 1, ["Creates.", "Correct.", "Removes.", "Changes."]),
  Q("q-081-2", "Concept", "What does a 5xx status mean?", ["Success", "Redirect", "A client error", "A server error"], 3, ["2xx.", "3xx.", "4xx.", "Correct."]),
  Q("q-081-3", "Predict the output", "What is printed for a 201 response?", ["true", "false", "201", "undefined"], 0, ["Correct: 200 to 299 are ok.", "201 is a success.", "That is status.", "ok is a boolean."], "console.log(res.ok);"),
  Q("q-081-4", "Identify the bug", "Why does every created todo look like a failure?", ["POST is wrong", "The check only accepts status 200", "The body is missing", "fetch failed"], 1, ["It is correct.", "Correct: use res.ok.", "It is present.", "It succeeded."], "if (res.status !== 200) showError();"),
  Q("q-081-5", "Concept", "Which header describes the format of the body you send?", ["Accept", "Content-Type", "Location", "Host"], 1, ["Accept is what you want back.", "Correct.", "Points to a new resource.", "Set by the browser."]),
  Q("q-081-6", "Compare two solutions", "How should you read the category from a URL?", ["address.split(\"category=\")[1]", "new URL(address).searchParams.get(\"category\")", "A regular expression on the whole page", "eval"], 1, ["Fragile.", "Correct.", "Unrelated.", "Never."])
 ],
 "summary": ["HTTP requests have a method, URL, headers and an optional body.", "Responses have a status code, headers and a body.", "res.ok is true for every 2xx status.", "Use the URL API to read and build addresses."],
 "relatedProject": "project-32", "next": "lesson-082",
 "prompts": PR("HTTP requests and responses", "Explain HTTP methods, status codes and headers using a library as the analogy.", "Give me five fetch calls to a fictional API and ask which status each returns.", "My code reports an error although the server created the item.", "Create three exercises on reading statuses, headers and URLs.", "Review my API client code for wrong status checks and fragile URL handling.")
}
D81 = {"id": "debug-081", "slug": "status-string-compare", "lesson": "lesson-081", "level": 4, "category": "HTTP status", "title": "Every product looks missing", "env": "worker",
 "problem": "A stock checker should print each product's stock, but it reports every product as missing, even ones that exist.",
 "reproduce": ["Press **Run Code**.", "Log res.status and typeof res.status.", "Compare with the value in the if."],
 "expected": "Desk lamp: 12 in stock\nProduct 99: missing", "actual": "Product 1: missing\nProduct 99: missing",
 "broken": """
  async function stock(id) {
    const res = await fetch("https://api.example.com/products/" + id);
    if (res.status === "200") {
      const p = await res.json();
      return p.name + ": " + p.stock + " in stock";
    }
    return "Product " + id + ": missing";
  }
  console.log(await stock(1));
  console.log(await stock(99));
 """,
 "fixed": """
  async function stock(id) {
    const res = await fetch("https://api.example.com/products/" + id);
    if (res.ok) {
      const p = await res.json();
      return p.name + ": " + p.stock + " in stock";
    }
    return "Product " + id + ": missing";
  }
  console.log(await stock(1));
  console.log(await stock(99));
 """,
 "hints": ["What type is res.status?", "It is the number 200, and === never equals a number to a string.", "Compare with res.ok (or the number 200)."],
 "tests": [{"name": "Prints stock and missing", "kind": "output", "expect": ["Desk lamp: 12 in stock", "Product 99: missing"]}],
 "rootCause": "res.status is a number, but it was compared with the string \"200\" using strict equality, so the success branch never ran.",
 "prevention": ["Use res.ok for success checks.", "Remember status is a number.", "Test both a success and a failure response."]}

# ------------------------------------------------------------------ Lesson 82
L82 = {
 "number": 82,
 "openingQuestion": "fetch gave you a Response. How do you get usable data out of it, and what if the server sends an error or broken JSON?",
 "objective": "Use fetch to load JSON, read response bodies with json() and text(), check res.ok, and write a reusable getJSON helper with clear errors.",
 "prerequisites": ["lesson-081"], "estimatedMinutes": 45, "skills": ["http", "fetch"],
 "starter": {"code": "const res = await fetch(\"https://api.example.com/products?category=home\");\nconst products = await res.json();\nfor (const p of products) console.log(p.name + \" - $\" + p.price);\n",
  "note": API_NOTE},
 "beginner": [
  "`fetch(url)` returns a promise for a **Response**. `await` it to get the response object.",
  "The body is read separately: `await res.json()` parses JSON into objects and arrays; `await res.text()` gives the raw text.",
  "fetch does **not** reject for 404 or 500. Check `res.ok` (or `res.status`) yourself before using the data.",
  "fetch **does** reject (throws with await) when the request cannot be made at all, for example when the network is down."
 ],
 "professional": [
  "Wrap the pattern once: `getJSON(url)` fetches, checks `res.ok`, reads the body, and throws an `Error` with the status and the server's message. Everything else stays short.",
  "A body can only be read once. If you may need it twice (for logging and parsing), call `res.clone()` or read `text()` and parse it yourself with `JSON.parse` in a try/catch.",
  "`res.json()` rejects with a `SyntaxError` when the server sends invalid JSON, which happens with error pages or proxies. Report that differently from HTTP errors.",
  "Check the shape of the data you received (arrays, required fields) before rendering it: APIs change and fields can be missing."
 ],
 "definitions": [
  {"term": "fetch", "definition": "The browser function that sends an HTTP request and returns a promise for the Response."},
  {"term": "Response.json()", "definition": "Reads the body and parses it as JSON, returning a promise."},
  {"term": "Response.text()", "definition": "Reads the body as a string, returning a promise."},
  {"term": "res.ok", "definition": "True when the status is between 200 and 299."},
  {"term": "Body consumed", "definition": "A response body can be read only once; a second read throws."}
 ],
 "visual": {"object": "object-064", "title": "Fetch request inspector", "caption": "Build a fetch call, send it to the practice API, and see the request and the parsed response side by side."},
 "examples": [
  EX("json", "Loading a JSON list", "await the response, then await its JSON.", """
    const res = await fetch("https://api.example.com/users");
    const users = await res.json();
    console.log(Array.isArray(users), users.length);
    for (const u of users) console.log(`${u.name} <${u.email}> (${u.role})`);
   """, ["true 3", "Ada Park <ada@example.com> (admin)", "Ben Ito <ben@example.com> (editor)", "Cy Moreau <cy@example.com> (viewer)"], ["Forgetting the second await on res.json()."], "Print only the editors.", ["fetch", "json()"], "fetch", "team directory"),
  EX("not-ok", "Errors are responses too", "A 404 resolves normally; check ok and read the error message from the body.", """
    const res = await fetch("https://api.example.com/products/42");
    console.log("rejected?", false, "| ok:", res.ok, "| status:", res.status);
    const body = await res.json();
    console.log("server says:", body.error);
   """, ["rejected? false | ok: false | status: 404", "server says: Product 42 not found"], ["Assuming fetch throws for 404 and only using try/catch."], "Show a friendly message when the status is 404.", ["res.ok", "error bodies"], "fetch", "product page"),
  EX("get-json", "A reusable getJSON helper", "One helper turns every non-ok response into an Error with a useful message.", """
    async function getJSON(path) {
      const res = await fetch("https://api.example.com" + path);
      const data = await res.json().catch(() => null);
      if (!res.ok) throw new Error(`${res.status} ${res.statusText}: ${data?.error ?? "no details"}`);
      return data;
    }
    for (const path of ["/weather?city=Lisbon", "/weather?city=Atlantis", "/weather"]) {
      try {
        const w = await getJSON(path);
        console.log(w.city, w.temp + "°" + w.units, w.condition);
      } catch (e) {
        console.log("Error:", e.message);
      }
    }
   """, ["Lisbon 19°C Sunny", "Error: 404 Not Found: No weather for Atlantis", "Error: 400 Bad Request: The city parameter is required."], ["Copying the same fetch-check-parse code into every function."], "Add a units parameter to getJSON's callers.", ["helpers", "error messages"], "fetch", "weather widget", difficulty="intermediate"),
  EX("bad-json", "When the body is not JSON", "res.json() rejects with a SyntaxError; reading text first lets you report it clearly.", """
    async function readJSON(path) {
      const res = await fetch("https://api.example.com" + path);
      const text = await res.text();
      try {
        return { ok: true, data: JSON.parse(text) };
      } catch (e) {
        return { ok: false, problem: e.name + " in response from " + path, preview: text.slice(0, 18) };
      }
    }
    console.log(await readJSON("/products/4"));
    console.log(await readJSON("/broken-json"));
    console.log((await readJSON("/text")).problem);
   """, ["{ok: true, data: {id: 4, name: \"Gel pens\", price: 3.25, category: \"office\", stock: 25}}", "{ok: false, problem: \"SyntaxError in response from /broken-json\", preview: \"{\\\"name\\\": \\\"Lamp\\\", p\"}", "SyntaxError in response from /text"], ["Assuming every 200 response contains valid JSON."], "Return the HTTP status along with the problem.", ["JSON.parse", "text()", "SyntaxError"], "fetch", "API client", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "missing-second-await", "title": "The list has no length", "objective": "Await the body as well as the response.",
   "starter": """
    const res = await fetch("https://api.example.com/products?category=outdoor");
    const products = res.json();
    console.log(products.length + " outdoor products");
   """,
   "prediction": {"question": "What does the starter print?", "options": ["2 outdoor products", "undefined outdoor products", "0 outdoor products", "It throws"], "answer": 1, "explanation": "res.json() returns a promise, and a promise has no length property."},
   "instructions": ["Predict, then run.", "Fix the code so it prints `2 outdoor products`.", "Press **Run Tests**."],
   "sampleInput": "category=outdoor", "expectedOutput": "2 outdoor products",
   "hints": ["What does res.json() return?", "A promise.", "const products = await res.json();"],
   "solution": """
    const res = await fetch("https://api.example.com/products?category=outdoor");
    const products = await res.json();
    console.log(products.length + " outdoor products");
   """,
   "tests": [{"name": "Prints 2 outdoor products", "kind": "output", "expect": ["2 outdoor products"]}]},
  {"type": "B", "slug": "get-json-helper", "title": "Write getJSON", "objective": "Centralise fetch, status checks and parsing.",
   "starter": """
    // getJSON(path): fetch "https://api.example.com" + path.
    // If res.ok, return the parsed JSON.
    // Otherwise throw new Error("HTTP <status>: <error from the body>").
    async function getJSON(path) {
      // TODO
    }
    console.log((await getJSON("/users/2")).name);
    try {
      await getJSON("/users/7");
    } catch (e) {
      console.log(e.message);
    }
   """,
   "instructions": ["Complete `getJSON(path)`.", "Return the data for ok responses; throw `HTTP <status>: <error>` otherwise, using the `error` field of the JSON body.", "Press **Run Tests**."],
   "sampleInput": "/users/2, /users/7", "expectedOutput": "Ben Ito\nHTTP 404: User 7 not found",
   "hints": ["const res = await fetch(\"https://api.example.com\" + path);", "const data = await res.json();", "if (!res.ok) throw new Error(\"HTTP \" + res.status + \": \" + data.error);"],
   "solution": """
    async function getJSON(path) {
      const res = await fetch("https://api.example.com" + path);
      const data = await res.json();
      if (!res.ok) throw new Error("HTTP " + res.status + ": " + data.error);
      return data;
    }
    console.log((await getJSON("/users/2")).name);
    try {
      await getJSON("/users/7");
    } catch (e) {
      console.log(e.message);
    }
   """,
   "tests": [{"name": "Prints the name and the error", "kind": "output", "expect": ["Ben Ito", "HTTP 404: User 7 not found"]}, {"name": "Rejects for a bad request", "kind": "value", "expr": "getJSON(\"/weather\").then(() => \"resolved\", (e) => e.message)", "expect": "HTTP 400: The city parameter is required."}]},
  {"type": "C", "slug": "low-stock", "title": "A low-stock report", "objective": "Load JSON and transform it into a report.",
   "starter": """
    // Load https://api.example.com/products and print a report:
    // "Low stock (under 10):" followed by one line per product with stock under 10,
    // sorted by stock (lowest first), formatted "- Water bottle: 0 (sold out)" or "- Plant pot: 3".
    // Write the rule as lowStock(products) returning the sorted list.
   """,
   "instructions": ["Fetch all products and write `lowStock(products)` that keeps stock under 10, sorted lowest first.", "Print the heading and one line per product; a stock of 0 adds ` (sold out)`.", "Press **Run Tests**."],
   "sampleInput": "6 products", "expectedOutput": "Low stock (under 10):\n- Water bottle: 0 (sold out)\n- Plant pot: 3\n- Camping mug: 7",
   "hints": ["const products = await (await fetch(\"https://api.example.com/products\")).json();", "products.filter((p) => p.stock < 10).sort((a, b) => a.stock - b.stock)", "p.stock === 0 ? \" (sold out)\" : \"\""],
   "solution": """
    const lowStock = (products) => products.filter((p) => p.stock < 10).sort((a, b) => a.stock - b.stock);
    const res = await fetch("https://api.example.com/products");
    const products = await res.json();
    console.log("Low stock (under 10):");
    for (const p of lowStock(products)) console.log("- " + p.name + ": " + p.stock + (p.stock === 0 ? " (sold out)" : ""));
   """,
   "tests": [{"name": "Prints the report", "kind": "output", "expect": ["Low stock (under 10):", "- Water bottle: 0 (sold out)", "- Plant pot: 3", "- Camping mug: 7"]}, {"name": "lowStock rule", "kind": "value", "expr": "lowStock([{ stock: 9 }, { stock: 10 }, { stock: 2 }]).map((p) => p.stock)", "expect": [2, 9]}]}
 ],
 "prediction": {"code": "const res = await fetch(\"https://api.example.com/text\");\nconst first = await res.text();\nconsole.log(first);\nconsole.log(res.bodyUsed);\n", "question": "What is printed?", "options": ["Hello from the practice API, then false", "Hello from the practice API, then true", "[object Promise], then true", "It throws"], "answer": 1, "explanation": "text() reads the body, after which bodyUsed is true and the body cannot be read again."},
 "debugging": "debug-082",
 "scenario": {"title": "A weather widget that fails gracefully", "text": "A travel site shows the weather for each destination. When the weather service returns 404 for an unknown city or sends broken JSON, the widget shows \"Weather unavailable\" instead of crashing the whole page.", "code": "const res = await fetch(\"https://api.example.com/weather?city=Oslo\");\nconst w = res.ok ? await res.json() : null;\nconsole.log(w ? w.city + \": \" + w.temp + \"°C\" : \"Weather unavailable\");\n"},
 "quiz": [
  Q("q-082-1", "Concept", "What does fetch resolve with?", ["The JSON data", "A Response object", "A string", "The status code"], 1, ["You must read the body.", "Correct.", "Use text().", "That is a property."]),
  Q("q-082-2", "Concept", "When does fetch reject?", ["On any 4xx or 5xx status", "When the request cannot be made at all, such as a network failure", "Never", "When the JSON is invalid"], 1, ["Those resolve.", "Correct.", "It can.", "That is res.json()."]),
  Q("q-082-3", "Identify the bug", "Why is data a Promise?", ["fetch failed", "res.json() was not awaited", "The URL is wrong", "JSON is invalid"], 1, ["It worked.", "Correct.", "Not the issue.", "Not the issue."], "const data = res.json();"),
  Q("q-082-4", "Predict the output", "What happens on the second read?", ["Same text again", "It rejects because the body was already used", "Empty string", "null"], 1, ["Bodies are read once.", "Correct.", "No.", "No."], "await res.text();\nawait res.text();"),
  Q("q-082-5", "Concept", "What does res.json() do with invalid JSON?", ["Returns null", "Rejects with a SyntaxError", "Returns the text", "Fixes it"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-082-6", "Compare two solutions", "Ten functions call the same API. Which is better?", ["Repeat fetch, status check and parsing in each", "One getJSON helper that checks ok and throws clear errors", "Skip the status check", "Use XMLHttpRequest everywhere"], 1, ["Duplicated logic drifts.", "Correct.", "Hides errors.", "Older API, same problem."])
 ],
 "summary": ["fetch resolves with a Response; read the body with json() or text().", "fetch does not reject for error statuses, so check res.ok.", "Invalid JSON makes res.json() reject with a SyntaxError.", "A getJSON helper keeps fetch code short and errors clear."],
 "relatedProject": "project-31", "next": "lesson-083",
 "prompts": PR("fetch and JSON", "Explain fetch, Response objects and res.json() with a parcel delivery analogy.", "Give me five fetch snippets and ask what each prints, including error statuses.", "My page shows undefined when the API returns an error.", "Create three exercises on loading JSON and handling error responses.", "Review my fetch code for missing ok checks, double body reads and unclear error messages.")
}
D82 = {"id": "debug-082", "slug": "error-body-as-data", "lesson": "lesson-082", "level": 4, "category": "fetch", "title": "The profile says Hello, undefined", "env": "worker",
 "problem": "A greeting loads user 5, which does not exist. Instead of the fallback message, the page shows \"Hello, undefined\" and the catch never runs.",
 "reproduce": ["Press **Run Code**.", "Log res.status before reading the body.", "Look at what the JSON body contains for a 404."],
 "expected": "Could not load user 5 (404)", "actual": "Hello, undefined",
 "broken": """
  async function greet(id) {
    try {
      const res = await fetch("https://api.example.com/users/" + id);
      const user = await res.json();
      console.log("Hello, " + user.name);
    } catch (e) {
      console.log("Could not load user " + id);
    }
  }
  await greet(5);
 """,
 "fixed": """
  async function greet(id) {
    const res = await fetch("https://api.example.com/users/" + id);
    if (!res.ok) {
      console.log("Could not load user " + id + " (" + res.status + ")");
      return;
    }
    const user = await res.json();
    console.log("Hello, " + user.name);
  }
  await greet(5);
 """,
 "hints": ["Does fetch reject for a 404?", "No: the error body { error: ... } is parsed as if it were a user.", "Check res.ok before treating the body as data."],
 "tests": [{"name": "Reports the missing user", "kind": "output", "expect": ["Could not load user 5 (404)"]}],
 "rootCause": "fetch resolves for 404 responses, so the error body was parsed and used as user data; the catch block only runs for network failures.",
 "prevention": ["Check res.ok on every response.", "Treat error bodies as errors, not data.", "Test with ids that do not exist."]}

# ------------------------------------------------------------------ Lesson 83
L83 = {
 "number": 83,
 "openingQuestion": "A search box sends \"desk & lamp\" to an API, a list needs page 2, and a profile request needs an access token. Where does each piece of information go?",
 "objective": "Build query strings safely with URLSearchParams, send request headers such as Accept and Authorization, and read response headers such as totals for pagination.",
 "prerequisites": ["lesson-082"], "estimatedMinutes": 45, "skills": ["http", "query-parameters"],
 "starter": {"code": "const url = new URL(\"https://api.example.com/products\");\nurl.searchParams.set(\"category\", \"office\");\nurl.searchParams.set(\"sort\", \"price\");\nconsole.log(url.href);\nconst res = await fetch(url);\nconsole.log((await res.json()).map((p) => p.name).join(\", \"));\n",
  "note": API_NOTE},
 "beginner": [
  "**Query parameters** come after `?` in a URL as `name=value` pairs joined by `&`: `/products?category=office&sort=price`. They filter, sort and page through data.",
  "Build them with **URLSearchParams** or `url.searchParams`, which encode spaces, `&`, `#` and accents correctly. Never glue user input into URLs by hand.",
  "**Request headers** travel with the request: `Accept: application/json` asks for JSON, `Authorization: Bearer <token>` proves who you are.",
  "Pass headers to fetch with `{ headers: { \"Accept\": \"application/json\" } }`, and read response headers with `res.headers.get(\"Name\")`."
 ],
 "professional": [
  "Without encoding, user text can change the meaning of a URL: `&` starts a new parameter and `#` cuts off the rest. URLSearchParams or `encodeURIComponent` prevent this.",
  "Pagination APIs usually take `page` and `limit` (or a cursor) and report totals in a header such as `X-Total-Count` or in the body. Compute the number of pages from it.",
  "Never put secrets in the URL: query strings end up in logs, history and analytics. Credentials belong in headers, and real secrets belong on a server, not in browser code.",
  "Header names are case-insensitive (`res.headers.get(\"x-total-count\")` works) and the Headers object can be iterated with `for...of`."
 ],
 "definitions": [
  {"term": "Query parameter", "definition": "A name=value pair in the part of a URL after ?, used to filter, sort or page."},
  {"term": "URLSearchParams", "definition": "A built-in object that reads, builds and encodes query strings."},
  {"term": "URL encoding", "definition": "Replacing special characters such as spaces and & with %XX codes so they are safe in a URL."},
  {"term": "Authorization header", "definition": "A request header that carries credentials such as a bearer token."},
  {"term": "Pagination", "definition": "Splitting a long list into pages requested one at a time."}
 ],
 "visual": {"object": "object-064", "title": "Fetch request inspector", "caption": "Add query parameters and headers and see the exact request the practice API receives in its echo."},
 "examples": [
  EX("encode", "Encoding user input", "URLSearchParams encodes characters that would otherwise break the URL.", """
    const term = "desk & lamp #1";
    const naive = "https://api.example.com/echo?q=" + term + "&page=2";
    const safe = new URL("https://api.example.com/echo");
    safe.searchParams.set("q", term);
    safe.searchParams.set("page", "2");
    console.log("naive:", new URL(naive).searchParams.get("q"), "| page:", new URL(naive).searchParams.get("page"));
    console.log("safe:", safe.search);
    const echo = await (await fetch(safe)).json();
    console.log("server got:", echo.query.q, "| page:", echo.query.page);
   """, ["naive: desk  | page: null", "safe: ?q=desk+%26+lamp+%231&page=2", "server got: desk & lamp #1 | page: 2"], ["Concatenating user input into a URL."], "Try a term with an accent such as café.", ["URLSearchParams", "encoding"], "query parameters", "search box"),
  EX("filters", "Filters from an object", "Turn a filter object into parameters, skipping empty values.", """
    function productsURL(filters) {
      const url = new URL("https://api.example.com/products");
      for (const [key, value] of Object.entries(filters)) {
        if (value !== "" && value != null) url.searchParams.set(key, String(value));
      }
      return url;
    }
    const url = productsURL({ category: "home", maxPrice: 20, q: "", sort: null });
    console.log(url.search);
    const items = await (await fetch(url)).json();
    console.log(items.map((p) => p.name + " $" + p.price).join(" | "));
   """, ["?category=home&maxPrice=20", "Plant pot $15"], ["Sending empty parameters such as q= that some APIs treat as \"match nothing\"."], "Add inStock: true to the filters.", ["filters", "Object.entries"], "query parameters", "product filters", difficulty="intermediate"),
  EX("headers", "Sending and reading headers", "Request headers go in the fetch options; the echo endpoint shows what arrived.", """
    const res = await fetch("https://api.example.com/echo", {
      headers: { "Accept": "application/json", "X-Request-Id": "demo-42" }
    });
    const echo = await res.json();
    console.log(echo.headers.accept, echo.headers["x-request-id"]);
    let profile = await fetch("https://api.example.com/profile");
    console.log("without token:", profile.status);
    profile = await fetch("https://api.example.com/profile", { headers: { Authorization: "Bearer demo-token" } });
    console.log("with token:", profile.status, (await profile.json()).plan);
   """, ["application/json demo-42", "without token: 401", "with token: 200 Pro"], ["Putting tokens in the query string, where they end up in logs and history."], "Send an Accept-Language header and print it from the echo.", ["headers", "Authorization"], "query parameters", "account page", difficulty="intermediate"),
  EX("pagination", "Paging with a total header", "limit and page select a slice; X-Total-Count gives the number of pages.", """
    async function getPage(page, limit) {
      const url = new URL("https://api.example.com/products");
      url.searchParams.set("limit", limit);
      url.searchParams.set("page", page);
      const res = await fetch(url);
      const total = Number(res.headers.get("X-Total-Count"));
      return { items: await res.json(), pages: Math.ceil(total / limit) };
    }
    let page = 1, pages = 1;
    do {
      const result = await getPage(page, 4);
      pages = result.pages;
      console.log("page " + page + " of " + pages + ": " + result.items.map((p) => p.id).join(","));
      page++;
    } while (page <= pages);
   """, ["page 1 of 2: 1,2,3,4", "page 2 of 2: 5,6"], ["Guessing the number of pages instead of reading the total."], "Use limit 2 and count the pages.", ["pagination", "response headers"], "query parameters", "catalogue", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "unencoded-city", "title": "The weather search drops the units", "objective": "Encode parameters with URLSearchParams.",
   "starter": """
    const city = "Oslo#north";
    const res = await fetch("https://api.example.com/echo?city=" + city + "&units=f");
    const echo = await res.json();
    console.log("city=" + echo.query.city + " units=" + echo.query.units);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["city=Oslo#north units=f", "city=Oslo units=undefined", "city=Oslo#north units=undefined", "It throws"], "answer": 1, "explanation": "# starts the URL fragment, so everything after it, including &units=f, never reaches the server."},
   "instructions": ["Predict, then run.", "Build the URL with `URL` and `searchParams` so both parameters arrive intact.", "Press **Run Tests**."],
   "sampleInput": "Oslo#north", "expectedOutput": "city=Oslo#north units=f",
   "hints": ["const url = new URL(\"https://api.example.com/echo\");", "url.searchParams.set(\"city\", city);", "url.searchParams.set(\"units\", \"f\"); then fetch(url)."],
   "solution": """
    const city = "Oslo#north";
    const url = new URL("https://api.example.com/echo");
    url.searchParams.set("city", city);
    url.searchParams.set("units", "f");
    const res = await fetch(url);
    const echo = await res.json();
    console.log("city=" + echo.query.city + " units=" + echo.query.units);
   """,
   "tests": [{"name": "Both parameters arrive", "kind": "output", "expect": ["city=Oslo#north units=f"]}]},
  {"type": "B", "slug": "authorized-request", "title": "Load the profile with a token", "objective": "Send an Authorization header.",
   "starter": """
    // loadProfile(token): GET https://api.example.com/profile with the header
    // Authorization: Bearer <token>. Return "<name> (<plan>)" when ok,
    // or "Not signed in (<status>)" otherwise.
    // The practice token is "demo-token" (fictional).
    async function loadProfile(token) {
      // TODO
    }
    console.log(await loadProfile("demo-token"));
    console.log(await loadProfile("wrong"));
   """,
   "instructions": ["Complete `loadProfile(token)` with an `Authorization: Bearer <token>` header.", "Return `Ada Park (Pro)` for a valid token and `Not signed in (401)` otherwise.", "Press **Run Tests**."],
   "sampleInput": "demo-token, wrong", "expectedOutput": "Ada Park (Pro)\nNot signed in (401)",
   "hints": ["fetch(url, { headers: { Authorization: \"Bearer \" + token } })", "if (!res.ok) return \"Not signed in (\" + res.status + \")\";", "const p = await res.json(); return p.name + \" (\" + p.plan + \")\";"],
   "solution": """
    async function loadProfile(token) {
      const res = await fetch("https://api.example.com/profile", { headers: { Authorization: "Bearer " + token } });
      if (!res.ok) return "Not signed in (" + res.status + ")";
      const p = await res.json();
      return p.name + " (" + p.plan + ")";
    }
    console.log(await loadProfile("demo-token"));
    console.log(await loadProfile("wrong"));
   """,
   "tests": [{"name": "Prints both results", "kind": "output", "expect": ["Ada Park (Pro)", "Not signed in (401)"]}, {"name": "No token in the URL", "kind": "check", "code": "return !/profile\\?/.test(__jspa.source)", "expectText": "the token is sent as a header"}]},
  {"type": "C", "slug": "search-client", "title": "A search client with pages", "objective": "Combine parameters, headers and pagination.",
   "starter": """
    // search(term, page) fetches /products with q=term, limit=2 and page,
    // and returns { names, page, pages } using the X-Total-Count header.
    // Print every page for the term "o" like:
    // "page 1/2: Notebook, Water bottle"
   """,
   "instructions": ["Write `search(term, page)` building the URL with searchParams (`q`, `limit=2`, `page`).", "Return the product names, the page and the total number of pages from `X-Total-Count`.", "Loop over all pages for the term `o`, print one line per page, and press **Run Tests**."],
   "sampleInput": "term o", "expectedOutput": "page 1/2: Notebook, Water bottle\npage 2/2: Plant pot",
   "hints": ["Which products contain o? Check the list in the practice API.", "pages = Math.ceil(Number(res.headers.get(\"X-Total-Count\")) / 2)", "Loop while page <= pages."],
   "solution": """
    async function search(term, page) {
      const url = new URL("https://api.example.com/products");
      url.searchParams.set("q", term);
      url.searchParams.set("limit", "2");
      url.searchParams.set("page", String(page));
      const res = await fetch(url);
      const items = await res.json();
      const pages = Math.ceil(Number(res.headers.get("X-Total-Count")) / 2);
      return { names: items.map((p) => p.name), page, pages };
    }
    let page = 1, pages = 1;
    do {
      const r = await search("o", page);
      pages = r.pages;
      console.log("page " + r.page + "/" + r.pages + ": " + r.names.join(", "));
      page++;
    } while (page <= pages);
   """,
   "tests": [{"name": "Prints all pages", "kind": "output", "expect": ["page 1/2: Notebook, Water bottle", "page 2/2: Plant pot"]}, {"name": "search returns the page count", "kind": "value", "expr": "search(\"pen\", 1).then((r) => [r.names, r.pages])", "expect": [["Gel pens"], 1]}]}
 ],
 "prediction": {"code": "const p = new URLSearchParams({ q: \"tea & cake\", page: 2 });\nconsole.log(p.toString());\n", "question": "What is printed?", "options": ["q=tea & cake&page=2", "q=tea+%26+cake&page=2", "q=tea%20&%20cake&page=2", "q=tea&cake&page=2"], "answer": 1, "explanation": "URLSearchParams encodes spaces as + and & as %26, so the value stays one parameter."},
 "debugging": "debug-083",
 "scenario": {"title": "Shareable search links", "text": "A shop keeps the current filters in the page URL (?category=home&sort=price&page=2), built with URLSearchParams. Customers can share or bookmark a search, and the page reads the same parameters back to restore it.", "code": "const params = new URLSearchParams(\"category=home&sort=price&page=2\");\nconsole.log(Object.fromEntries(params));\n"},
 "quiz": [
  Q("q-083-1", "Concept", "Where do query parameters go?", ["In the request body", "After ? in the URL", "In the Authorization header", "In the status code"], 1, ["Not for GET filters.", "Correct.", "No.", "No."]),
  Q("q-083-2", "Identify the bug", "Why does the server receive q=\"rock \" only?", ["The server is wrong", "The & in the term was not encoded, so it started a new parameter", "fetch trims text", "Spaces are not allowed"], 1, ["It parsed what it received.", "Correct.", "No.", "They are encoded."], "fetch(\"/search?q=\" + \"rock & roll\")"),
  Q("q-083-3", "Concept", "Where should an access token be sent?", ["In the query string", "In the Authorization header", "In the URL hash", "In a cookie named token, always"], 1, ["It leaks into logs.", "Correct.", "Never sent to the server.", "Not always appropriate."]),
  Q("q-083-4", "Predict the output", "What is printed?", ["2", "\"2\"", "null", "undefined"], 0, ["Correct: get returns the string 2, printed as 2.", "console.log prints strings without quotes.", "It exists.", "It exists."], "console.log(new URL(\"https://a.test/?page=2\").searchParams.get(\"page\"));"),
  Q("q-083-5", "Concept", "With 23 items and limit 5, how many pages are there?", ["4", "5", "23", "6"], 1, ["Not enough.", "Correct: Math.ceil(23 / 5).", "No.", "Too many."]),
  Q("q-083-6", "Compare two solutions", "Which builds a search URL safely?", ["\"/search?q=\" + input", "url.searchParams.set(\"q\", input)", "input.replace(\" \", \"+\")", "escape(input)"], 1, ["Breaks on & and #.", "Correct.", "Only the first space, and not &.", "Deprecated."])
 ],
 "summary": ["Query parameters filter, sort and page data.", "Build them with URL and URLSearchParams so input is encoded.", "Send headers in fetch options; read response headers with get.", "Credentials go in headers, never in URLs."],
 "relatedProject": "project-32", "next": "lesson-084",
 "prompts": PR("query parameters and headers", "Explain query strings, URL encoding and request headers with a pizza order analogy.", "Give me five URLs built from user input and ask what the server receives.", "My search breaks when the user types & or #.", "Create three exercises on URLSearchParams, headers and pagination.", "Review my API calls for unencoded input, tokens in URLs and hard-coded page counts.")
}
D83 = {"id": "debug-083", "slug": "bearer-missing", "lesson": "lesson-083", "level": 4, "category": "Request headers", "title": "Always \"Sign in required\"", "env": "worker",
 "problem": "The account page sends the practice token but the API keeps answering 401 Sign in required.",
 "reproduce": ["Press **Run Code**.", "Send the same headers to /echo and look at what arrives.", "Compare the Authorization value with the format the API expects."],
 "expected": "Plan: Pro", "actual": "401 Sign in required...",
 "broken": """
  const token = "demo-token";
  const res = await fetch("https://api.example.com/profile", { headers: { Authorization: token } });
  if (res.ok) console.log("Plan: " + (await res.json()).plan);
  else console.log(res.status + " " + (await res.json()).error.slice(0, 16) + "...");
 """,
 "fixed": """
  const token = "demo-token";
  const res = await fetch("https://api.example.com/profile", { headers: { Authorization: "Bearer " + token } });
  if (res.ok) console.log("Plan: " + (await res.json()).plan);
  else console.log(res.status + " " + (await res.json()).error.slice(0, 16) + "...");
 """,
 "hints": ["What exact value does the API expect in the header?", "Bearer tokens are sent as \"Bearer <token>\".", "Add the Bearer prefix."],
 "tests": [{"name": "Loads the plan", "kind": "output", "expect": ["Plan: Pro"]}],
 "rootCause": "The Authorization header carried the bare token without the required \"Bearer \" scheme, so the API rejected it.",
 "prevention": ["Follow the API documentation's header format exactly.", "Inspect requests with an echo endpoint or the browser's Network panel.", "Keep header building in one helper."]}

# ------------------------------------------------------------------ Lesson 84
L84 = {
 "number": 84,
 "openingQuestion": "Reading data is half the story. How does a form send a new order, a correction or a deletion to a server?",
 "objective": "Send data with POST, PATCH and DELETE: serialise JSON bodies, set Content-Type, read 201 responses and Location headers, and show validation errors from 422 responses.",
 "prerequisites": ["lesson-083", "lesson-061"], "estimatedMinutes": 50, "skills": ["http", "post-requests"],
 "starter": {"code": "const res = await fetch(\"https://api.example.com/orders\", {\n  method: \"POST\",\n  headers: { \"Content-Type\": \"application/json\" },\n  body: JSON.stringify({ items: [{ id: 2, qty: 3 }, { id: 4, qty: 1 }] })\n});\nconsole.log(res.status, res.headers.get(\"Location\"));\nconsole.log(await res.json());\n",
  "note": API_NOTE},
 "beginner": [
  "To send data, give fetch a second argument: `{ method: \"POST\", headers, body }`.",
  "For JSON, the body must be a **string**: `JSON.stringify(data)`, plus the header `Content-Type: application/json` so the server knows how to read it.",
  "A successful create usually returns **201 Created**, the new item in the body and its address in the **Location** header.",
  "If the data is wrong, many APIs answer **400** or **422** with details about each field. Show those messages next to the form fields."
 ],
 "professional": [
  "PATCH sends only the fields that change; PUT replaces the whole resource. DELETE usually returns 204 No Content, which has no body to parse.",
  "Forms can be sent as `application/x-www-form-urlencoded` with `new URLSearchParams(new FormData(form))`, or converted to an object for JSON. Pick what the API documents.",
  "Disable the submit button while a request is in flight and re-enable it in `finally`; double submissions create duplicate orders because POST is not idempotent.",
  "Validate in the browser for quick feedback, but always handle server validation too: the server is the source of truth."
 ],
 "definitions": [
  {"term": "Request body", "definition": "The data sent with a request, such as a JSON string."},
  {"term": "JSON.stringify", "definition": "Turns a JavaScript value into a JSON string for sending."},
  {"term": "201 Created", "definition": "The status for a successfully created resource, often with a Location header."},
  {"term": "422 Unprocessable Content", "definition": "The status for well-formed data that fails validation."},
  {"term": "Idempotent", "definition": "Safe to repeat: doing it twice has the same effect as once. POST is not idempotent."}
 ],
 "visual": {"object": "object-066", "title": "JSON response validator", "caption": "Send different request bodies and see which ones the server accepts, which fields fail validation and why."},
 "examples": [
  EX("post-json", "Creating an order", "Stringify the body, set the content type, and read the 201 response.", """
    async function createOrder(items) {
      const res = await fetch("https://api.example.com/orders", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ items })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error);
      return { id: data.id, total: data.total, location: res.headers.get("Location") };
    }
    console.log(await createOrder([{ id: 1, qty: 1 }, { id: 2, qty: 2 }]));
   """, ["{id: \"ord-1001\", total: 33.99, location: \"/orders/ord-1001\"}"], ["Sending the object itself as the body, which becomes \"[object Object]\"."], "Order product 3 twice and read the total.", ["POST", "JSON.stringify", "201"], "POST requests", "checkout"),
  EX("validation", "Showing validation errors", "A 422 response lists what is wrong with each field.", """
    async function sendFeedback(form) {
      const res = await fetch("https://api.example.com/feedback", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form)
      });
      const data = await res.json();
      if (res.status === 422) {
        for (const [field, message] of Object.entries(data.errors)) console.log("  " + field + ": " + message);
        return "fix the form";
      }
      return res.ok ? "thanks, " + data.name : "error " + res.status;
    }
    console.log(await sendFeedback({ name: "", message: "Great" }));
    console.log(await sendFeedback({ name: "Lin", message: "The new search is very fast." }));
   """, ["  name: Name is required.", "  message: Message must be at least 10 characters.", "fix the form", "thanks, Lin"], ["Showing a generic \"Something went wrong\" and hiding the field errors."], "Add the email field and send an invalid one.", ["422", "validation"], "POST requests", "feedback form"),
  EX("patch-delete", "Updating and deleting", "PATCH sends changed fields; DELETE returns 204 with no body.", """
    const base = "https://api.example.com/todos/";
    const json = { "Content-Type": "application/json" };
    let res = await fetch(base + 2, { method: "PATCH", headers: json, body: JSON.stringify({ done: true }) });
    const updated = await res.json();
    console.log(res.status, updated.title, "done:", updated.done);
    res = await fetch(base + 3, { method: "DELETE" });
    console.log(res.status, "body:", JSON.stringify(await res.text()));
    res = await fetch(base + 3);
    console.log("after delete:", res.status);
   """, ["200 Build the weather widget done: true", "204 body: \"\"", "after delete: 404"], ["Calling res.json() on a 204 response, which has no body."], "PATCH the title of todo 1.", ["PATCH", "DELETE", "204"], "POST requests", "task manager", difficulty="intermediate"),
  EX("form-data", "Sending a form", "URLSearchParams turns form fields into a urlencoded body; the content type is set for you.", """
    const fields = new URLSearchParams();
    fields.append("name", "Sam");
    fields.append("message", "Please add a dark mode option.");
    const res = await fetch("https://api.example.com/feedback", { method: "POST", body: fields });
    console.log(res.status, (await res.json()).received);
    const echo = await fetch("https://api.example.com/echo", { method: "PUT", body: fields });
    const e = await echo.json();
    console.log(e.headers["content-type"]);
    console.log(e.body);
   """, ["201 true", "application/x-www-form-urlencoded;charset=UTF-8", "name=Sam&message=Please+add+a+dark+mode+option."], ["Setting Content-Type to JSON while sending form-encoded data."], "Send the same data as JSON instead.", ["URLSearchParams", "form encoding"], "POST requests", "contact form", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "object-body", "title": "The server says the body is not JSON", "objective": "Serialise the body and set the content type.",
   "starter": """
    const res = await fetch("https://api.example.com/todos", {
      method: "POST",
      body: { title: "Buy stamps" }
    });
    console.log(res.status, (await res.json()).error ?? "created");
   """,
   "prediction": {"question": "What does the starter print?", "options": ["201 created", "415 Send JSON with the header Content-Type: application/json.", "400 undefined", "It throws"], "answer": 1, "explanation": "An object body becomes the text \"[object Object]\" with a text/plain type, so the API refuses it with 415."},
   "instructions": ["Predict, then run.", "Send the todo as JSON with the right header so it prints `201 created`.", "Press **Run Tests**."],
   "sampleInput": "{ title: \"Buy stamps\" }", "expectedOutput": "201 created",
   "hints": ["What does fetch do with an object body?", "body: JSON.stringify({ title: \"Buy stamps\" })", "headers: { \"Content-Type\": \"application/json\" }"],
   "solution": """
    const res = await fetch("https://api.example.com/todos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title: "Buy stamps" })
    });
    console.log(res.status, (await res.json()).error ?? "created");
   """,
   "tests": [{"name": "Prints 201 created", "kind": "output", "expect": ["201 created"]}]},
  {"type": "B", "slug": "toggle-todo", "title": "Toggle a todo", "objective": "Read, then PATCH a resource.",
   "starter": """
    // toggleTodo(id): GET /todos/<id>, then PATCH it with { done: !done }.
    // Return "<title>: done" or "<title>: not done" from the PATCH response.
    async function toggleTodo(id) {
      // TODO
    }
    console.log(await toggleTodo(1));
    console.log(await toggleTodo(2));
   """,
   "instructions": ["Complete `toggleTodo(id)` with a GET followed by a PATCH that flips `done`.", "Use JSON with the right Content-Type and return the text from the PATCH response.", "Press **Run Tests**."],
   "sampleInput": "1, 2", "expectedOutput": "Read the fetch chapter: not done\nBuild the weather widget: done",
   "hints": ["const todo = await (await fetch(url)).json();", "fetch(url, { method: \"PATCH\", headers: { \"Content-Type\": \"application/json\" }, body: JSON.stringify({ done: !todo.done }) })", "const t = await res.json(); return t.title + \": \" + (t.done ? \"done\" : \"not done\");"],
   "solution": """
    async function toggleTodo(id) {
      const url = "https://api.example.com/todos/" + id;
      const todo = await (await fetch(url)).json();
      const res = await fetch(url, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ done: !todo.done })
      });
      const t = await res.json();
      return t.title + ": " + (t.done ? "done" : "not done");
    }
    console.log(await toggleTodo(1));
    console.log(await toggleTodo(2));
   """,
   "tests": [{"name": "Prints both toggles", "kind": "output", "expect": ["Read the fetch chapter: not done", "Build the weather widget: done"]}, {"name": "Uses PATCH", "kind": "check", "code": "return /PATCH/.test(__jspa.source)", "expectText": "method PATCH"}]},
  {"type": "C", "slug": "checkout-client", "title": "A checkout client", "objective": "Send an order and handle every outcome.",
   "starter": """
    // placeOrder(cart): cart is an array of { id, qty }.
    // POST it to /orders as { items: cart }.
    // Return "Order ord-NNNN: $<total>" for 201,
    // "Problem: <error>" for 422, and "Failed: <status>" for anything else.
    // Print placeOrder for: [{ id: 6, qty: 2 }], [], and [{ id: 1, qty: 0 }].
   """,
   "instructions": ["Write `placeOrder(cart)`.", "Handle 201, 422 and other statuses as described, formatting the total with two decimals.", "Print the three results and press **Run Tests**."],
   "sampleInput": "three carts", "expectedOutput": "Order ord-1001: $30.00\nProblem: An order needs at least one item.\nProblem: Quantity must be a whole number of at least 1.",
   "hints": ["const res = await fetch(url, { method: \"POST\", headers, body: JSON.stringify({ items: cart }) });", "const data = await res.json();", "if (res.status === 201) return \"Order \" + data.id + \": $\" + data.total.toFixed(2);"],
   "solution": """
    async function placeOrder(cart) {
      const res = await fetch("https://api.example.com/orders", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ items: cart })
      });
      const data = await res.json();
      if (res.status === 201) return "Order " + data.id + ": $" + data.total.toFixed(2);
      if (res.status === 422) return "Problem: " + data.error;
      return "Failed: " + res.status;
    }
    console.log(await placeOrder([{ id: 6, qty: 2 }]));
    console.log(await placeOrder([]));
    console.log(await placeOrder([{ id: 1, qty: 0 }]));
   """,
   "tests": [{"name": "Prints the three outcomes", "kind": "output", "expect": ["Order ord-1001: $30.00", "Problem: An order needs at least one item.", "Problem: Quantity must be a whole number of at least 1."]}, {"name": "Unknown product", "kind": "value", "expr": "placeOrder([{ id: 9, qty: 1 }])", "expect": "Problem: Unknown product 9"}]}
 ],
 "prediction": {"code": "const body = JSON.stringify({ qty: 2, note: undefined });\nconsole.log(body);\n", "question": "What is sent as the body?", "options": ["{\"qty\":2,\"note\":undefined}", "{\"qty\":2}", "{\"qty\":2,\"note\":null}", "[object Object]"], "answer": 1, "explanation": "JSON has no undefined, so JSON.stringify leaves that property out."},
 "debugging": "debug-084",
 "scenario": {"title": "Preventing duplicate orders", "text": "Customers on slow connections double-click Pay. The checkout disables the button while the POST is in flight, shows the server's validation messages on 422, and re-enables the button in finally, so a failed request can be retried without creating two orders.", "code": "let sending = false;\nasync function pay() {\n  if (sending) return console.log(\"ignored double click\");\n  sending = true;\n  try { await new Promise((r) => setTimeout(r, 10)); console.log(\"paid once\"); } finally { sending = false; }\n}\npay(); pay();\n"},
 "quiz": [
  Q("q-084-1", "Concept", "What must a JSON request body be?", ["An object", "A string made with JSON.stringify", "A Map", "A FormData object"], 1, ["fetch would send [object Object].", "Correct.", "No.", "That is form encoding."]),
  Q("q-084-2", "Concept", "Which header tells the server the body is JSON?", ["Accept: application/json", "Content-Type: application/json", "Authorization", "Location"], 1, ["That asks for JSON back.", "Correct.", "Credentials.", "Response header."]),
  Q("q-084-3", "Predict the output", "A DELETE returns 204. What does await res.text() give?", ["\"\"", "null", "It throws", "\"No Content\""], 0, ["Correct: an empty string.", "text() gives a string.", "Not for text().", "That is statusText."]),
  Q("q-084-4", "Identify the bug", "Why do two orders appear after a double-click?", ["The server duplicates orders", "The button stays enabled while the POST is in flight", "JSON.stringify runs twice", "201 is wrong"], 1, ["It did what it was asked twice.", "Correct.", "Not the cause.", "It is right."], "button.onclick = () => fetch(\"/orders\", { method: \"POST\", body });"),
  Q("q-084-5", "Concept", "Which method changes some fields of an existing resource?", ["GET", "POST", "PATCH", "DELETE"], 2, ["Reads.", "Creates.", "Correct.", "Removes."]),
  Q("q-084-6", "Compare two solutions", "The server answers 422 with per-field errors. What should the page do?", ["Show \"Something went wrong\"", "Show each message next to its field", "Retry automatically", "Ignore it"], 1, ["Not helpful.", "Correct.", "It will fail again.", "Data is lost."])
 ],
 "summary": ["POST creates, PATCH changes, DELETE removes.", "Send JSON as a string with Content-Type: application/json.", "201 means created; read Location and the returned item.", "Show 422 validation messages next to the fields."],
 "relatedProject": "project-38", "next": "lesson-085",
 "prompts": PR("POST requests", "Explain POST, PATCH and DELETE with a library book request as the analogy.", "Give me five fetch calls that send data and ask which status each returns.", "The API keeps saying my body is not JSON.", "Create three exercises on sending JSON, handling 422 and deleting.", "Review my form submission code for missing headers, double submits and hidden validation errors.")
}
D84 = {"id": "debug-084", "slug": "double-stringify", "lesson": "lesson-084", "level": 4, "category": "Request bodies", "title": "An order needs at least one item?", "env": "worker",
 "problem": "The checkout sends a cart with two items, but the API answers that the order has no items.",
 "reproduce": ["Press **Run Code**.", "Send the same body to /echo and print what arrives.", "Look at the quotes in the body."],
 "expected": "201 ord-1001", "actual": "422 An order needs at least one item.",
 "broken": """
  const cart = { items: [{ id: 4, qty: 2 }, { id: 2, qty: 1 }] };
  const payload = JSON.stringify(cart);
  const res = await fetch("https://api.example.com/orders", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  console.log(res.status, data.id ?? data.error);
 """,
 "fixed": """
  const cart = { items: [{ id: 4, qty: 2 }, { id: 2, qty: 1 }] };
  const res = await fetch("https://api.example.com/orders", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(cart)
  });
  const data = await res.json();
  console.log(res.status, data.id ?? data.error);
 """,
 "hints": ["What is JSON.stringify of a string?", "The cart was stringified twice, so the server parses a string, not an object.", "Stringify the object exactly once."],
 "tests": [{"name": "Creates the order", "kind": "output", "expect": ["201 ord-1001"]}],
 "rootCause": "The body was stringified twice, so the server received a JSON string containing JSON instead of an object with items.",
 "prevention": ["Stringify once, right where the body is built.", "Echo the request to see exactly what is sent.", "Name variables by type: payloadJson versus payload."]}

# ------------------------------------------------------------------ Lesson 85
L85 = {
 "number": 85,
 "openingQuestion": "Trains go through tunnels, servers restart and users type faster than responses arrive. How does an app stay correct when requests fail, hang or arrive out of order?",
 "objective": "Handle network failures, cancel requests with AbortController, add timeouts, retry temporary failures with backoff, and ignore stale responses.",
 "prerequisites": ["lesson-084", "lesson-080"], "estimatedMinutes": 55, "skills": ["http", "resilience"],
 "starter": {"code": "const controller = new AbortController();\nsetTimeout(() => controller.abort(), 50);\ntry {\n  await fetch(\"https://api.example.com/slow?ms=1000\", { signal: controller.signal });\n} catch (e) {\n  console.log(e.name + \": the request was cancelled\");\n}\n",
  "note": API_NOTE + " /slow waits before answering, /flaky fails a few times first and /network-error always fails."},
 "beginner": [
  "Requests can fail in different ways: the network is down (fetch **rejects** with a TypeError), the server answers with an error status (fetch **resolves**, `res.ok` is false), or the answer takes too long.",
  "An **AbortController** cancels a request: pass `controller.signal` to fetch and call `controller.abort()`. The fetch then rejects with an `AbortError`.",
  "A **timeout** is an abort after a delay: start a timer that calls `abort()`, and clear it when the response arrives.",
  "Some failures are temporary (503 Service Unavailable, network blips). **Retrying** a few times, waiting a little longer each time, often succeeds."
 ],
 "professional": [
  "Retry only what is safe and temporary: network errors, 408, 429 and 5xx, and only idempotent requests (GET, PUT, DELETE) unless the API supports idempotency keys for POST. Never retry 400, 401, 404 or 422.",
  "Exponential backoff (100, 200, 400 ms...) with a little random jitter avoids hammering a struggling server; respect a Retry-After header when present.",
  "Race conditions: when a user types quickly, an older search can answer after a newer one. Abort the previous request, or keep a request counter and ignore stale responses.",
  "`AbortSignal.timeout(ms)` and `AbortSignal.any([...])` build timeout signals directly in modern browsers; the manual controller-plus-timer version shown here works everywhere."
 ],
 "definitions": [
  {"term": "AbortController", "definition": "An object whose signal can cancel fetch requests and other async work."},
  {"term": "AbortError", "definition": "The error a cancelled fetch rejects with."},
  {"term": "Timeout", "definition": "Giving up on an operation after a set time."},
  {"term": "Retry with backoff", "definition": "Trying a failed operation again after increasing delays."},
  {"term": "Race condition", "definition": "A bug where the result depends on which of several async operations finishes first."}
 ],
 "visual": {"object": "object-069", "title": "Retry and backoff explorer", "caption": "Send a request to a flaky endpoint and watch each attempt, the waits between them and the final outcome."},
 "examples": [
  EX("kinds", "Three kinds of failure", "A network failure rejects; an error status resolves; each needs its own handling.", """
    async function attempt(path) {
      try {
        const res = await fetch("https://api.example.com" + path);
        return res.ok ? "ok " + res.status : "server answered " + res.status;
      } catch (e) {
        return "request failed: " + e.name + " (" + e.message + ")";
      }
    }
    console.log(await attempt("/users/1"));
    console.log(await attempt("/status/503"));
    console.log(await attempt("/network-error"));
   """, ["ok 200", "server answered 503", "request failed: TypeError (Failed to fetch)"], ["Handling only one of the failure types."], "Add a 404 path and decide how the user should be told.", ["network errors", "status errors"], "resilience", "status page"),
  EX("timeout", "A request with a timeout", "Abort after a limit, and clear the timer when the response arrives in time.", """
    async function fetchWithTimeout(url, ms) {
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(new Error("Timed out after " + ms + " ms")), ms);
      try {
        return await fetch(url, { signal: controller.signal });
      } finally {
        clearTimeout(timer);
      }
    }
    const fast = await fetchWithTimeout("https://api.example.com/slow?ms=20", 100);
    console.log("fast:", fast.status);
    try {
      await fetchWithTimeout("https://api.example.com/slow?ms=500", 50);
    } catch (e) {
      console.log("slow:", e.message);
    }
   """, ["fast: 200", "slow: Timed out after 50 ms"], ["Forgetting to clear the timer, which aborts nothing but keeps a timer alive."], "Use 30 ms as the limit for the fast request.", ["AbortController", "timeouts"], "resilience", "API client", difficulty="intermediate"),
  EX("retry", "Retrying with backoff", "Retry temporary failures with growing waits; give up after a limit.", """
    const wait = (ms) => new Promise((r) => setTimeout(r, ms));
    async function getWithRetry(url, { retries = 3, base = 10 } = {}) {
      for (let attempt = 1; ; attempt++) {
        const res = await fetch(url);
        const temporary = res.status === 503 || res.status === 429;
        if (!temporary || attempt > retries) return { status: res.status, attempts: attempt };
        const delay = base * 2 ** (attempt - 1);
        console.log("attempt " + attempt + " got " + res.status + ", waiting " + delay + " ms");
        await wait(delay);
      }
    }
    console.log(await getWithRetry("https://api.example.com/flaky?key=a&fails=2"));
    console.log(await getWithRetry("https://api.example.com/status/404"));
   """, ["attempt 1 got 503, waiting 10 ms", "attempt 2 got 503, waiting 20 ms", "{status: 200, attempts: 3}", "{status: 404, attempts: 1}"], ["Retrying 404 or 422, which will never succeed."], "Set fails=5 and see the retry limit stop it.", ["retries", "exponential backoff"], "resilience", "sync service", difficulty="intermediate"),
  EX("stale", "Ignoring stale search results", "Abort the previous search when a new one starts, so an old answer can never overwrite a newer one.", """
    let current = null;
    const shown = [];
    async function search(term, delay) {
      current?.abort();
      const controller = new AbortController();
      current = controller;
      try {
        const res = await fetch("https://api.example.com/products?q=" + encodeURIComponent(term) + "&delay=" + delay, { signal: controller.signal });
        const items = await res.json();
        shown.push(term + ": " + items.map((p) => p.name).join(", "));
      } catch (e) {
        if (e.name !== "AbortError") throw e;
        shown.push(term + ": cancelled");
      }
    }
    await Promise.all([search("p", 60), search("pe", 40), search("pen", 10)]);
    console.log(shown.join(" | "));
   """, ["p: cancelled | pe: cancelled | pen: Gel pens"], ["Letting every response update the page, so a slow old result replaces the newest one."], "Remove the abort and see which result is shown last.", ["race conditions", "AbortController"], "resilience", "live search", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "reused-controller", "title": "Every search after the first is cancelled", "objective": "Create a fresh AbortController per request.",
   "starter": """
    const controller = new AbortController();
    async function search(term) {
      controller.abort();
      try {
        const res = await fetch("https://api.example.com/products?q=" + term, { signal: controller.signal });
        return term + ": " + (await res.json()).length + " results";
      } catch (e) {
        return term + ": " + e.name;
      }
    }
    console.log(await search("lamp"));
    console.log(await search("mug"));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["lamp: 1 results, mug: 1 results", "lamp: AbortError, mug: AbortError", "lamp: 1 results, mug: AbortError", "It throws"], "answer": 1, "explanation": "The single controller is aborted before the first request, and an aborted signal stays aborted forever."},
   "instructions": ["Predict, then run.", "Keep cancelling the previous request, but give each request its own controller.", "Press **Run Tests**."],
   "sampleInput": "lamp, mug", "expectedOutput": "lamp: 1 results\nmug: 1 results",
   "hints": ["Can an aborted signal be reused?", "No. Abort the previous controller, then create a new one.", "let current = null; current?.abort(); current = new AbortController();"],
   "solution": """
    let current = null;
    async function search(term) {
      current?.abort();
      current = new AbortController();
      try {
        const res = await fetch("https://api.example.com/products?q=" + term, { signal: current.signal });
        return term + ": " + (await res.json()).length + " results";
      } catch (e) {
        return term + ": " + e.name;
      }
    }
    console.log(await search("lamp"));
    console.log(await search("mug"));
   """,
   "tests": [{"name": "Both searches succeed", "kind": "output", "expect": ["lamp: 1 results", "mug: 1 results"]}]},
  {"type": "B", "slug": "should-retry", "title": "Decide what to retry", "objective": "Classify failures as temporary or permanent.",
   "starter": """
    // shouldRetry(outcome, method): outcome is { status } for a response
    // or { networkError: true } when fetch rejected.
    // Retry network errors, 408, 429 and 5xx, but only for GET, PUT and DELETE.
    function shouldRetry(outcome, method) {
      // TODO
    }
    console.log(shouldRetry({ status: 503 }, "GET"), shouldRetry({ status: 404 }, "GET"), shouldRetry({ networkError: true }, "POST"));
   """,
   "instructions": ["Complete `shouldRetry(outcome, method)`.", "Return true only for temporary failures (network error, 408, 429, 500 to 599) of idempotent methods (GET, PUT, DELETE).", "Press **Run Tests**."],
   "sampleInput": "three outcomes", "expectedOutput": "true false false",
   "hints": ["const idempotent = [\"GET\", \"PUT\", \"DELETE\"].includes(method.toUpperCase());", "const temporary = outcome.networkError || [408, 429].includes(outcome.status) || outcome.status >= 500;", "return idempotent && temporary;"],
   "solution": """
    function shouldRetry(outcome, method) {
      const idempotent = ["GET", "PUT", "DELETE"].includes(method.toUpperCase());
      const temporary = outcome.networkError === true || [408, 429].includes(outcome.status) || outcome.status >= 500;
      return idempotent && temporary;
    }
    console.log(shouldRetry({ status: 503 }, "GET"), shouldRetry({ status: 404 }, "GET"), shouldRetry({ networkError: true }, "POST"));
   """,
   "tests": [{"name": "Prints true false false", "kind": "output", "expect": ["true false false"]}, {"name": "More cases", "kind": "value", "expr": "[shouldRetry({ status: 429 }, \"put\"), shouldRetry({ status: 422 }, \"GET\"), shouldRetry({ networkError: true }, \"DELETE\"), shouldRetry({ status: 500 }, \"POST\")]", "expect": [True, False, True, False]}]},
  {"type": "C", "slug": "resilient-get", "title": "A resilient getJSON", "objective": "Combine timeouts, retries and error reporting.",
   "starter": """
    // resilientGet(path, { retries, timeout }):
    // - fetch "https://api.example.com" + path with a timeout (abort after `timeout` ms)
    // - retry 503 responses and network errors up to `retries` extra times, waiting 10 ms between tries
    // - return the parsed JSON on success
    // - throw Error("Gave up after N attempts") when retries run out,
    //   or Error("HTTP <status>") for other failed statuses.
    // Print: resilientGet("/flaky?key=x&fails=1", { retries: 2, timeout: 200 }) -> attempt number
    //        resilientGet("/flaky?key=y&fails=5", { retries: 2, timeout: 200 }) -> error message
    //        resilientGet("/products/77", { retries: 2, timeout: 200 }) -> error message
   """,
   "instructions": ["Write `resilientGet(path, { retries, timeout })` as described.", "Print the attempt number from the first call's JSON, then the two error messages.", "Press **Run Tests**."],
   "sampleInput": "three paths", "expectedOutput": "attempt 2\nGave up after 3 attempts\nHTTP 404",
   "hints": ["Loop for attempt = 1..retries + 1.", "Inside: an AbortController, setTimeout(() => c.abort(), timeout), and clearTimeout in finally.", "if (res.status === 503 || network error) continue after waiting; else if (!res.ok) throw new Error(\"HTTP \" + res.status);"],
   "solution": """
    const wait = (ms) => new Promise((r) => setTimeout(r, ms));
    async function resilientGet(path, { retries = 2, timeout = 1000 } = {}) {
      const attempts = retries + 1;
      for (let attempt = 1; attempt <= attempts; attempt++) {
        const controller = new AbortController();
        const timer = setTimeout(() => controller.abort(), timeout);
        let res;
        try {
          res = await fetch("https://api.example.com" + path, { signal: controller.signal });
        } catch (e) {
          res = null;
        } finally {
          clearTimeout(timer);
        }
        if (res && res.ok) return res.json();
        if (res && res.status !== 503) throw new Error("HTTP " + res.status);
        if (attempt < attempts) await wait(10);
      }
      throw new Error("Gave up after " + attempts + " attempts");
    }
    console.log("attempt " + (await resilientGet("/flaky?key=x&fails=1", { retries: 2, timeout: 200 })).attempt);
    for (const path of ["/flaky?key=y&fails=5", "/products/77"]) {
      try {
        await resilientGet(path, { retries: 2, timeout: 200 });
      } catch (e) {
        console.log(e.message);
      }
    }
   """,
   "tests": [{"name": "Prints the three outcomes", "kind": "output", "expect": ["attempt 2", "Gave up after 3 attempts", "HTTP 404"]}, {"name": "Times out a slow request", "kind": "value", "expr": "resilientGet(\"/slow?ms=400\", { retries: 0, timeout: 30 }).then(() => \"ok\", (e) => e.message)", "expect": "Gave up after 1 attempts"}]}
 ],
 "prediction": {"code": "const c = new AbortController();\nc.abort();\ntry {\n  await fetch(\"https://api.example.com/users\", { signal: c.signal });\n  console.log(\"loaded\");\n} catch (e) {\n  console.log(e.name);\n}\n", "question": "What is printed?", "options": ["loaded", "AbortError", "TypeError", "Nothing"], "answer": 1, "explanation": "The signal is already aborted, so fetch rejects immediately with an AbortError."},
 "debugging": "debug-085",
 "scenario": {"title": "A delivery app on the move", "text": "A courier app syncs deliveries while drivers pass through tunnels. GET requests time out after five seconds and retry with backoff, confirmations are sent with an idempotency key so a retried POST cannot record a delivery twice, and stale screens are refreshed only with the latest response.", "code": "const delays = [1, 2, 3].map((n) => 100 * 2 ** (n - 1));\nconsole.log(\"backoff ms:\", delays.join(\", \"));\n"},
 "quiz": [
  Q("q-085-1", "Concept", "What happens to fetch when the network is unavailable?", ["It resolves with status 0", "It rejects with a TypeError", "It retries forever", "It returns null"], 1, ["Not in fetch.", "Correct.", "No.", "No."]),
  Q("q-085-2", "Concept", "How do you cancel a fetch?", ["fetch.cancel()", "Pass an AbortController's signal and call abort()", "Throw an error", "Close the tab"], 1, ["Does not exist.", "Correct.", "Does not stop the request.", "Not a solution."]),
  Q("q-085-3", "Concept", "Which response should be retried?", ["404 Not Found", "422 Unprocessable Content", "503 Service Unavailable", "401 Unauthorized"], 2, ["Will not change.", "The data is wrong.", "Correct: temporary.", "Needs new credentials."]),
  Q("q-085-4", "Identify the bug", "Why do all requests after the first fail with AbortError?", ["The server blocks them", "One AbortController is reused after being aborted", "fetch is slow", "The signal is missing"], 1, ["No.", "Correct: create one per request.", "No.", "It is there."], "const c = new AbortController();\nfunction load(u) { c.abort(); return fetch(u, { signal: c.signal }); }"),
  Q("q-085-5", "Predict the output", "With base 100 ms and exponential backoff, what is the third wait?", ["100", "200", "300", "400"], 3, ["First.", "Second.", "That is linear.", "Correct."]),
  Q("q-085-6", "Compare two solutions", "Search results sometimes show an older term. Which fix is right?", ["Make the server faster", "Abort the previous request or ignore responses that are not the latest", "Add a longer debounce only", "Retry every search"], 1, ["Does not remove the race.", "Correct.", "Reduces it but does not remove it.", "Makes it worse."])
 ],
 "summary": ["Network errors reject; error statuses resolve with ok false.", "AbortController cancels requests and builds timeouts.", "Retry only temporary failures of idempotent requests, with backoff.", "Abort or ignore stale responses to avoid race conditions."],
 "relatedProject": "project-35", "next": "lesson-086",
 "prompts": PR("network failures, cancellation and retries", "Explain timeouts, retries with backoff and AbortController with a phone call analogy.", "Give me five failure scenarios and ask whether each should be retried.", "My search sometimes shows results for an old search term.", "Create three exercises on AbortController, timeouts and retry logic.", "Review my network code for missing timeouts, unsafe retries and race conditions.")
}
D85 = {"id": "debug-085", "slug": "retry-everything", "lesson": "lesson-085", "level": 4, "category": "Retries", "title": "A missing product takes forever to report", "env": "worker",
 "problem": "Loading a product that does not exist should fail quickly with \"HTTP 404\". Instead the client retries again and again before giving up with a vague message.",
 "reproduce": ["Press **Run Code**.", "Count the attempts it makes.", "Ask which statuses can ever succeed on a retry."],
 "expected": "attempts: 1, error: HTTP 404", "actual": "attempts: 4, error: Gave up",
 "broken": """
  let attempts = 0;
  async function get(path, retries = 3) {
    for (let i = 0; i <= retries; i++) {
      attempts++;
      const res = await fetch("https://api.example.com" + path);
      if (res.ok) return res.json();
    }
    throw new Error("Gave up");
  }
  try {
    await get("/products/404");
  } catch (e) {
    console.log("attempts: " + attempts + ", error: " + e.message);
  }
 """,
 "fixed": """
  let attempts = 0;
  async function get(path, retries = 3) {
    for (let i = 0; i <= retries; i++) {
      attempts++;
      const res = await fetch("https://api.example.com" + path);
      if (res.ok) return res.json();
      const temporary = res.status === 503 || res.status === 429 || res.status >= 500;
      if (!temporary) throw new Error("HTTP " + res.status);
    }
    throw new Error("Gave up");
  }
  try {
    await get("/products/404");
  } catch (e) {
    console.log("attempts: " + attempts + ", error: " + e.message);
  }
 """,
 "hints": ["Will a 404 ever turn into a 200 by asking again?", "The loop retries every failure, permanent or not.", "Throw immediately for statuses that are not temporary."],
 "tests": [{"name": "Fails fast with the status", "kind": "output", "expect": ["attempts: 1, error: HTTP 404"]}],
 "rootCause": "The retry loop treated every non-ok status as temporary, so permanent errors such as 404 were retried and their real status was lost.",
 "prevention": ["Retry only network errors, 408, 429 and 5xx.", "Report the real status when giving up.", "Test the retry logic with both temporary and permanent failures."]}

if __name__ == "__main__":
    for L in (L81, L82, L83, L84, L85): write_lesson(L)
    for D in (D81, D82, D83, D84, D85): write_debug(D)
    print("module 17 written")
