"""Level 5 mastery assessments (Modules 21–25). Imported by assessments.py."""
from assessments_l4 import Q, practical_task, A

m21 = [
 Q("m21-01", "m", "Editor tooling", "What does a linter do?", ["Formats spacing only", "Reports likely bugs and rule violations", "Runs tests", "Deploys code"], 1, ["That is a formatter.", "Correct.", "That is a test runner.", "No."]),
 Q("m21-02", "m", "DevTools", "Where do you see a failed request's status and response body?", ["Elements", "Network", "Console only", "Application"], 1, ["Shows the DOM.", "Correct.", "Only if logged.", "Shows storage."]),
 Q("m21-03", "m", "Git", "Which command records staged changes?", ["git add", "git commit", "git push", "git fetch"], 1, ["Stages.", "Correct.", "Uploads.", "Downloads."]),
 Q("m21-04", "m", "Git", "Two branches changed the same line. What happens on merge?", ["Git picks the newest", "A merge conflict you must resolve", "The merge is cancelled forever", "Both lines are kept silently"], 1, ["No.", "Correct.", "You can resolve it.", "No."]),
 Q("m21-05", "m", "GitHub", "What is a pull request for?", ["Downloading code", "Proposing and reviewing changes before merging", "Deleting branches", "Running npm"], 1, ["That is clone/pull.", "Correct.", "No.", "No."]),
 Q("m21-06", "m", "npm", "What does ^1.4.2 allow?", ["Only 1.4.2", "1.x.x from 1.4.2 up, not 2.0.0", "Any version", "1.4.x only"], 1, ["That is 1.4.2 exactly.", "Correct.", "That is *.", "That is ~1.4.2."]),
 Q("m21-07", "m", "npm", "Why commit package-lock.json?", ["It is required", "Everyone installs the same exact versions", "It stores secrets", "It speeds up Git"], 1, ["No.", "Correct.", "Never.", "No."]),
 Q("m21-08", "m", "Debugging", "What does a breakpoint do?", ["Deletes a line", "Pauses execution so values can be inspected", "Throws an error", "Skips a function"], 1, ["No.", "Correct.", "No.", "No."]),
]
p21 = practical_task("A package.json checker",
 ["Write `checkPackage(pkg)` that returns an array of problems for a package.json object, in this order:", "`\"name is required\"` when name is missing or empty; `\"version must be x.y.z\"` unless version matches /^\\d+\\.\\d+\\.\\d+$/; `\"missing script: test\"` when scripts.test is missing; and for each dependency whose range is `*` or `latest`: `\"<name> is not pinned\"`.", "Press **Run Code and Tests**."],
 '// write checkPackage here\n\nconsole.log(checkPackage({ name: "shop", version: "1.0", scripts: {}, dependencies: { express: "^4.21.0", chalk: "*" } }));\n',
 [{"name": "Reports problems", "kind": "output", "expect": ["[\"version must be x.y.z\", \"missing script: test\", \"chalk is not pinned\"]"]},
  {"name": "Valid package", "kind": "value", "expr": "checkPackage({ name: \"a\", version: \"1.2.3\", scripts: { test: \"node --test\" } }).length", "expect": 0},
  {"name": "Missing name", "kind": "value", "expr": "checkPackage({ version: \"1.0.0\", scripts: { test: \"x\" } })[0]", "expect": "name is required"}],
 '''function checkPackage(pkg) {
  const problems = [];
  if (!pkg.name) problems.push("name is required");
  if (!/^\\d+\\.\\d+\\.\\d+$/.test(pkg.version || "")) problems.push("version must be x.y.z");
  if (!(pkg.scripts && pkg.scripts.test)) problems.push("missing script: test");
  for (const [name, range] of Object.entries(pkg.dependencies || {})) if (range === "*" || range === "latest") problems.push(name + " is not pinned");
  return problems;
}

console.log(checkPackage({ name: "shop", version: "1.0", scripts: {}, dependencies: { express: "^4.21.0", chalk: "*" } }));
''')

m22 = [
 Q("m22-01", "m", "Node runtime", "Which object exists in Node but not in a browser page?", ["document", "window", "process", "localStorage"], 2, ["Browser.", "Browser.", "Correct.", "Browser."]),
 Q("m22-02", "m", "Node runtime", "For `node app.js build --watch`, what is process.argv[2]?", ["node", "app.js", "build", "--watch"], 2, ["Index 0.", "Index 1.", "Correct.", "Index 3."]),
 Q("m22-03", "m", "Modules", "A module is imported by three files. How many times does its top-level code run?", ["3", "1", "0", "Once per call"], 1, ["Modules are cached.", "Correct.", "It runs once.", "No."]),
 Q("m22-04", "m", "File system", "What does error.code ENOENT mean?", ["Permission denied", "No such file or directory", "Disk full", "Already exists"], 1, ["EACCES.", "Correct.", "ENOSPC.", "EEXIST."]),
 Q("m22-05", "m", "File system", "Why use path.join instead of + \"/\" +?", ["It is shorter", "It builds correct, normalised paths on every OS", "It reads files", "It is async"], 1, ["Not the reason.", "Correct.", "No.", "No."]),
 Q("m22-06", "m", "Configuration", "With DEBUG=false, what is Boolean(process.env.DEBUG)?", ["false", "true", "undefined", "An error"], 1, ["It is the string \"false\".", "Correct.", "No.", "No."]),
 Q("m22-07", "m", "Configuration", "What should be committed to Git?", [".env", ".env.example", "Both", "Neither"], 1, ["Never.", "Correct.", "No.", "Commit the example."]),
 Q("m22-08", "m", "CLI", "A CLI prints an error. How does a calling script know it failed?", ["It reads the text", "A non-zero exit code", "stdout is empty", "It cannot"], 1, ["Fragile.", "Correct.", "Not reliable.", "Exit codes exist for this."]),
]
p22 = practical_task("A file report script",
 ["`fs` is an academy.fs with several .txt files in `notes/`.", "Write async `report(fs, dir)` that reads every `.txt` file in `dir`, and writes `out/report.txt` (creating `out` if needed) with one line per file: `<name>: <word count> words`, sorted by name. It returns the number of files reported.", "Press **Run Code and Tests**."],
 'const fs = academy.fs({ "notes/b.txt": "one two three", "notes/a.txt": "hello world", "notes/c.md": "skip me" });\n// write report here\n\nconsole.log(await report(fs, "notes"));\nconsole.log(await fs.readFile("out/report.txt", "utf8"));\n',
 [{"name": "Writes the report", "kind": "output", "expect": ["2", "a.txt: 2 words\nb.txt: 3 words"]},
  {"name": "Empty folder", "kind": "value", "expr": "(async () => { const f = academy.fs({ \"e/\": \"\" }); return report(f, \"e\"); })()", "expect": 0}],
 '''const fs = academy.fs({ "notes/b.txt": "one two three", "notes/a.txt": "hello world", "notes/c.md": "skip me" });
async function report(fs, dir) {
  const names = (await fs.readdir(dir)).filter((n) => n.endsWith(".txt")).sort();
  const lines = [];
  for (const name of names) {
    const text = await fs.readFile(dir + "/" + name, "utf8");
    lines.push(name + ": " + text.split(/\\s+/).filter(Boolean).length + " words");
  }
  await fs.mkdir("out", { recursive: true });
  await fs.writeFile("out/report.txt", lines.join("\\n"));
  return names.length;
}

console.log(await report(fs, "notes"));
console.log(await fs.readFile("out/report.txt", "utf8"));
''')

m23 = [
 Q("m23-01", "m", "HTTP servers", "What happens if a handler never calls res.end()?", ["200 is sent", "The client waits until it times out", "The server crashes", "404 is sent"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m23-02", "m", "REST", "Which request updates some fields of product 7?", ["GET /products/7", "PATCH /products/7", "POST /updateProduct", "DELETE /products/7"], 1, ["Reads.", "Correct.", "Not RESTful.", "Deletes."]),
 Q("m23-03", "m", "REST", "Successful DELETE with no body. Which status?", ["200", "201", "204", "404"], 2, ["Possible with a body.", "Creation.", "Correct.", "No."]),
 Q("m23-04", "m", "Middleware", "A middleware neither responds nor calls next(). What happens?", ["The next middleware runs", "The request hangs", "500 is sent", "Nothing"], 1, ["Only with next().", "Correct.", "No.", "It hangs."]),
 Q("m23-05", "m", "Middleware", "Where must an error-handling middleware sit?", ["After the routes", "Around (before) the code it should catch", "Anywhere", "In a separate server"], 1, ["Too late in an onion model.", "Correct.", "Order matters.", "No."]),
 Q("m23-06", "m", "Databases", "Why use ? placeholders in SQL?", ["Speed only", "They prevent SQL injection by keeping values as data", "Required by SQL", "Formatting"], 1, ["Not the main reason.", "Correct.", "No.", "No."]),
 Q("m23-07", "m", "Authentication", "Signed in but not allowed to delete someone else's post. Status?", ["401", "403", "200", "500"], 1, ["They are signed in.", "Correct.", "No.", "No."]),
 Q("m23-08", "m", "Authentication", "How should passwords be stored?", ["Plain text", "Slow, salted hashes (bcrypt, scrypt, Argon2)", "Base64", "Encrypted with a shared key"], 1, ["Never.", "Correct.", "That is encoding.", "Reversible."]),
]
p23 = practical_task("A small database-backed API",
 ["Write async `createApi(db)` that creates a table `books (id INTEGER PRIMARY KEY, title TEXT NOT NULL)` and returns `academy.createServer(...)` handling:", "`POST /books` with `{ title }`: 400 `{\"error\":\"title is required\"}` for a missing or empty title, otherwise 201 with `{ id, title }`.", "`GET /books/:id`: 200 with the book, or 404 `{\"error\":\"Not found\"}`.", "Press **Run Code and Tests**."],
 '// write createApi here\n\nconst api = await createApi(academy.db());\nconst a = await api.request("POST", "/books", { body: { title: "Dune" } });\nconst b = await api.request("GET", "/books/1");\nconsole.log(a.status, b.status, b.body);\n',
 [{"name": "Creates and reads", "kind": "output", "expect": ["201 200 {\"id\":1,\"title\":\"Dune\"}"]},
  {"name": "Validates", "kind": "value", "expr": "createApi(academy.db()).then((s) => s.request(\"POST\", \"/books\", { body: { title: \"\" } })).then((r) => r.status + \" \" + r.body)", "expect": "400 {\"error\":\"title is required\"}"},
  {"name": "Missing book", "kind": "value", "expr": "createApi(academy.db()).then((s) => s.request(\"GET\", \"/books/9\")).then((r) => r.status)", "expect": 404}],
 '''async function createApi(db) {
  await db.exec("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT NOT NULL)");
  const send = (res, s, d) => { res.statusCode = s; res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(d)); };
  return academy.createServer(async (req, res) => {
    if (req.method === "POST" && req.url === "/books") {
      const { title } = await req.json();
      if (typeof title !== "string" || !title.trim()) return send(res, 400, { error: "title is required" });
      const r = await db.run("INSERT INTO books (title) VALUES (?)", [title.trim()]);
      return send(res, 201, { id: r.lastID, title: title.trim() });
    }
    const m = req.url.match(/^\\/books\\/(\\d+)$/);
    if (m && req.method === "GET") {
      const row = await db.get("SELECT id, title FROM books WHERE id = ?", [Number(m[1])]);
      return row ? send(res, 200, row) : send(res, 404, { error: "Not found" });
    }
    send(res, 404, { error: "Not found" });
  });
}

const api = await createApi(academy.db());
const a = await api.request("POST", "/books", { body: { title: "Dune" } });
const b = await api.request("GET", "/books/1");
console.log(a.status, b.status, b.body);
''')

m24 = [
 Q("m24-01", "m", "Unit testing", "Which assertion compares two arrays by content?", ["equal", "deepEqual", "ok", "match"], 1, ["References.", "Correct.", "Truthiness.", "Regex."]),
 Q("m24-02", "m", "Unit testing", "Tests pass alone but fail together. Likely cause?", ["Slow machine", "Shared state between tests", "Wrong runner", "Too many assertions"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m24-03", "m", "Integration testing", "What does an integration test check?", ["One function", "Several parts working together", "Code style", "Only the UI"], 1, ["Unit.", "Correct.", "Lint.", "End-to-end."]),
 Q("m24-04", "m", "Integration testing", "An async test uses .then without return or await. What happens?", ["Failures may be missed", "It always fails", "It runs twice", "It is skipped"], 0, ["Correct.", "Usually passes.", "No.", "No."]),
 Q("m24-05", "m", "TDD", "What is the TDD order?", ["Green, red, refactor", "Red, green, refactor", "Refactor, red, green", "Code, test"], 1, ["No.", "Correct.", "No.", "That is test-after."]),
 Q("m24-06", "m", "Mocking", "What does a mock add over a stub?", ["Speed", "It records its calls", "Real network access", "Types"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m24-07", "m", "Mocking", "How do you make a function that uses the current date testable?", ["Change the system clock", "Inject a now() function", "Run tests at night", "Use UTC"], 1, ["Fragile.", "Correct.", "No.", "Does not fix it."]),
 Q("m24-08", "m", "CI", "What does CI do on every pull request?", ["Deploys to users", "Runs install, lint, tests and build automatically", "Merges it", "Reviews it"], 1, ["That is CD.", "Correct.", "No.", "Humans review."]),
]
p24 = practical_task("Test a discount function with a mock clock",
 ["`discount(total, now)` gives 10% off on weekends (UTC Saturday or Sunday) for totals of 50 or more, otherwise 0. It is provided.", "Write a test suite with `academy.tests()` containing exactly these three passing tests: `\"weekend big order\"` (Saturday 2026-12-12, total 80 → 8), `\"weekday\"` (Wednesday 2026-12-09, total 80 → 0) and `\"small order\"` (Saturday, total 20 → 0). Pass `() => new Date(\"...T12:00:00Z\")` as now, then call `t.run()`.", "Press **Run Code and Tests**."],
 'const { assert } = academy;\nconst discount = (total, now) => { const d = now().getUTCDay(); return (d === 0 || d === 6) && total >= 50 ? total * 0.1 : 0; };\nconst t = academy.tests();\n// write the three tests here\n\nawait t.run();\n',
 [{"name": "Three passing tests", "kind": "output", "expect": ["✓ weekend big order", "✓ weekday", "✓ small order", "3 passed, 0 failed"]},
  {"name": "Uses an injected clock", "kind": "check", "code": "return /new Date\\(\"2026-12-1?\\d/.test(__jspa.source);"}],
 '''const { assert } = academy;
const discount = (total, now) => { const d = now().getUTCDay(); return (d === 0 || d === 6) && total >= 50 ? total * 0.1 : 0; };
const t = academy.tests();
const saturday = () => new Date("2026-12-12T12:00:00Z");
const wednesday = () => new Date("2026-12-09T12:00:00Z");
t.test("weekend big order", () => assert.equal(discount(80, saturday), 8));
t.test("weekday", () => assert.equal(discount(80, wednesday), 0));
t.test("small order", () => assert.equal(discount(20, saturday), 0));

await t.run();
''')

m25 = [
 Q("m25-01", "m", "Input validation", "Why validate on the server when the form validates too?", ["Speed", "Requests can bypass the form", "Browsers forget", "It is not needed"], 1, ["No.", "Correct.", "No.", "It is."]),
 Q("m25-02", "m", "Output encoding", "Which function encodes a value for a URL query string?", ["escapeHtml", "encodeURIComponent", "JSON.stringify", "btoa"], 1, ["HTML only.", "Correct.", "JSON.", "Base64."]),
 Q("m25-03", "m", "XSS", "Which DOM API is safe for untrusted text?", ["innerHTML", "textContent", "insertAdjacentHTML", "document.write"], 1, ["Parses HTML.", "Correct.", "Parses HTML.", "Parses HTML."]),
 Q("m25-04", "m", "XSS", "Why is a.href = userUrl risky?", ["Slow", "It may be a javascript: URL", "href is read-only", "It is not"], 1, ["No.", "Correct.", "No.", "It is."]),
 Q("m25-05", "m", "Secrets", "A key was committed then deleted in the next commit. What now?", ["Nothing", "Revoke and replace the key", "Make the repo private", "Rename the file"], 1, ["It is in history.", "Correct.", "Too late.", "No."]),
 Q("m25-06", "m", "Measurement", "One slow run among many. Which statistic shows the typical time?", ["Mean", "Median", "Max", "Sum"], 1, ["Skewed.", "Correct.", "Outlier.", "No."]),
 Q("m25-07", "m", "Optimisation", "Repeated lookups by id in a large array. Best fix?", ["A faster loop", "Build a Map once", "Sort the array each time", "Use reduce"], 1, ["Still O(n).", "Correct.", "Worse.", "Still O(n)."]),
 Q("m25-08", "m", "Memory", "Memory grows each time a panel opens and closes. Likely cause?", ["CSS", "Listeners or timers never removed", "Using const", "Too many functions"], 1, ["Unlikely.", "Correct.", "No.", "No."]),
]
p25 = practical_task("Safe comments and a fast lookup",
 ["Write `renderComments(list, comments)` that appends one `<li>` per comment to the `list` element, with the text `<author>: <text>` set safely (no HTML parsing).", "Write `authorCounts(comments)` that returns a Map from author to number of comments, in one pass.", "Press **Run Code and Tests**."],
 'const comments = [{ author: "Ada", text: "<b>Great</b>" }, { author: "Eve", text: "<img src=x onerror=alert(1)>" }, { author: "Ada", text: "Thanks" }];\nconst list = document.querySelector("#comments");\n// write renderComments and authorCounts here\n\nrenderComments(list, comments);\nconsole.log(list.children.length, list.querySelectorAll("img, b").length, [...authorCounts(comments)].join(" | "));\n',
 [{"name": "Renders safely and counts", "kind": "output", "expect": ["3 0 Ada,2 | Eve,1"]},
  {"name": "No HTML sinks", "kind": "check", "code": "return !/innerHTML|insertAdjacentHTML|outerHTML/.test(__jspa.source);"},
  {"name": "Text is kept", "kind": "value", "expr": "document.querySelector(\"#comments li\").textContent", "expect": "Ada: <b>Great</b>"}],
 '''const comments = [{ author: "Ada", text: "<b>Great</b>" }, { author: "Eve", text: "<img src=x onerror=alert(1)>" }, { author: "Ada", text: "Thanks" }];
const list = document.querySelector("#comments");
function renderComments(list, comments) {
  for (const c of comments) { const li = document.createElement("li"); li.textContent = c.author + ": " + c.text; list.append(li); }
}
function authorCounts(comments) {
  const counts = new Map();
  for (const c of comments) counts.set(c.author, (counts.get(c.author) || 0) + 1);
  return counts;
}

renderComments(list, comments);
console.log(list.children.length, list.querySelectorAll("img, b").length, [...authorCounts(comments)].join(" | "));
''', env="dom", html='<ul id="comments"></ul>')

ASSESS5 = [
 A(21, 101, "professional editors, browser DevTools, Git, GitHub collaboration, and npm with package.json", m21, p21),
 A(22, 106, "the Node.js runtime, modules, files and directories, environment variables and configuration, and command-line applications", m22, p22),
 A(23, 111, "HTTP servers, REST API design, routing and middleware, database integration, and authentication and authorisation", m23, p23),
 A(24, 116, "unit testing, integration testing, test-driven development, mocking and fixtures, and regression testing with CI", m24, p24),
 A(25, 121, "input validation and output encoding, XSS and safe DOM updates, secrets and dependency security, measuring performance, and optimisation and memory", m25, p25),
]
