"""Level 5 learning objects (081–097): professional-engineering laboratories. Each program runs in the sandboxed preview
and can use the academy stand-ins (academy.fs, academy.createServer, academy.db, academy.tests ...). Imported by resources.py."""
from objects_l2 import O
from objects_l3 import lab

P = "<p id=\"out\">Open the console below the preview.</p>"

OBJ5 = [
 O(81, "Git commit history visualizer", ["lesson-103"],
   "Make commits in a small model repository and watch the history grow: each commit records a snapshot, a message and a pointer to its parent.",
   "Git stores your project as a chain of commits. Each commit has an id (a hash of its contents), a message, an author and a link to the commit before it. The staging area decides what goes into the next commit. git log walks the chain backwards from HEAD; git diff compares two snapshots.",
   ["Run Commit chain and match each commit to its parent.", "In Staging, stage only one of the two changed files. What does the commit contain?", "Change a message in Commit chain. Why does the id change?"],
   ("Which command records the staged changes as a new commit?", ["git add", "git commit", "git push", "git status"], 1, "add stages, commit records, push uploads."),
   projects=("project-41",),
   programs=[
    lab("Commit chain", P, """
const hash = (text) => { let h = 0; for (const c of text) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h.toString(16).padStart(8, "0").slice(0, 7); };
const commits = [];
function commit(message, files) {
  const parent = commits.at(-1)?.id ?? null;
  const id = hash(message + JSON.stringify(files) + parent);
  commits.push({ id, parent, message, files });
}
commit("Initial commit", { "README.md": "# Shop" });
commit("Add cart", { "README.md": "# Shop", "cart.js": "export const items = [];" });
commit("Fix total rounding", { "README.md": "# Shop", "cart.js": "export const items = []; // cents" });
for (const c of [...commits].reverse()) console.log(c.id, (c.parent || "(root)").padEnd(7), c.message);
""", "git log shows newest first; each commit points at its parent."),
    lab("Staging", P, """
const working = { "app.js": "v2", "style.css": "v2", "notes.txt": "draft" };
const lastCommit = { "app.js": "v1", "style.css": "v1" };
const staged = {};
const add = (f) => { staged[f] = working[f]; };
add("app.js");
const status = Object.keys(working).map((f) => (f in staged ? "staged:    " : f in lastCommit ? "modified:  " : "untracked: ") + f);
console.log(status.join("\\n"));
console.log("next commit will contain:", Object.keys(staged));
""", "Only staged files go into the next commit.")]),
 O(82, "Git branch and merge simulator", ["lesson-103", "lesson-104"],
   "Create branches, commit on each and merge them, and see when Git can fast-forward and when it needs a merge commit or reports a conflict.",
   "A branch is a movable name pointing at a commit. Committing on a branch moves that name forward. Merging brings another branch's commits in: if your branch has not moved, Git just moves the pointer (fast-forward); otherwise it creates a merge commit with two parents. If both branches changed the same lines, Git stops with a conflict for you to resolve.",
   ["Run Fast-forward. Why is no merge commit needed?", "In Three-way merge, change both edits to the same line. What happens?", "Read the conflict markers. Which side is HEAD?"],
   ("main has not moved since feature branched off. What does merging feature into main do?", ["Creates a merge commit", "Fast-forwards main", "Reports a conflict", "Deletes feature"], 1, "main simply moves forward to feature's commit."),
   projects=("project-50",),
   programs=[
    lab("Fast-forward", P, """
const branches = { main: "c1" };
const parents = { c1: null };
let n = 1;
function commitOn(branch) { const id = "c" + ++n; parents[id] = branches[branch]; branches[branch] = id; return id; }
branches.feature = branches.main;
commitOn("feature"); commitOn("feature");
const isAncestor = (a, b) => { for (let c = b; c; c = parents[c]) if (c === a) return true; return false; };
if (isAncestor(branches.main, branches.feature)) { branches.main = branches.feature; console.log("fast-forward: main ->", branches.main); }
console.log(JSON.stringify(branches));
""", "main had not moved, so it just catches up."),
    lab("Three-way merge", P, """
function merge3(base, ours, theirs) {
  const out = [], conflicts = [];
  base.forEach((line, i) => {
    if (ours[i] === theirs[i]) out.push(ours[i]);
    else if (ours[i] === line) out.push(theirs[i]);
    else if (theirs[i] === line) out.push(ours[i]);
    else { conflicts.push(i + 1); out.push("<<<<<<< HEAD", ours[i], "=======", theirs[i], ">>>>>>> feature"); }
  });
  return { out, conflicts };
}
const base = ["title: Shop", "price: 10", "colour: blue"];
const r = merge3(base, ["title: Shop", "price: 12", "colour: blue"], ["title: My Shop", "price: 10", "colour: red"]);
console.log(r.conflicts.length ? "conflicts on lines " + r.conflicts : "clean merge");
console.log(r.out.join("\\n"));
""", "Different lines merge cleanly; the same line changed twice would conflict.")]),
 O(83, "npm dependency graph explorer", ["lesson-105", "lesson-123"],
   "Walk a package's dependency tree, see how many packages one install really brings in, and trace how a vulnerable package deep in the tree reaches your app.",
   "Every package you install can depend on others, which depend on others again. npm installs the whole tree and records exact versions in package-lock.json. A problem in any package, such as a security vulnerability, affects every package that depends on it. npm ls and npm explain show why a package is installed.",
   ["Run Tree and count the unique packages.", "In Why is it installed, change the vulnerable package. Which top-level dependency brings it in?", "Remove a top-level dependency. How many packages disappear?"],
   ("Your package.json lists 3 dependencies. How many packages can npm install?", ["Exactly 3", "3 or more, including their dependencies", "Fewer than 3", "Only dev dependencies"], 1, "Dependencies have dependencies."),
   projects=("project-41", "project-48"),
   programs=[
    lab("Tree", P, """
const deps = { app: ["express", "chalk"], express: ["body-parser", "debug"], "body-parser": ["debug", "qs"], debug: ["ms"], chalk: ["ansi-styles"], qs: [], ms: [], "ansi-styles": [] };
const seen = new Set();
function walk(name, depth) {
  console.log("  ".repeat(depth) + name + (seen.has(name) ? " (deduped)" : ""));
  if (seen.has(name)) return;
  seen.add(name);
  for (const d of deps[name]) walk(d, depth + 1);
}
walk("app", 0);
console.log("unique packages installed:", seen.size - 1);
""", "Shared dependencies are installed once (deduplicated)."),
    lab("Why is it installed", P, """
const deps = { app: ["express", "chalk"], express: ["body-parser", "debug"], "body-parser": ["debug", "qs"], debug: ["ms"], chalk: ["ansi-styles"], qs: [], ms: [], "ansi-styles": [] };
const vulnerable = "ms";
function paths(from, target, trail = [from]) {
  if (from === target) return [trail];
  return deps[from].flatMap((d) => paths(d, target, [...trail, d]));
}
for (const p of paths("app", vulnerable)) console.log(p.join(" > "));
""", "Every path from your app to the vulnerable package is a way it gets in.")]),
 O(84, "Node runtime explorer", ["lesson-106", "lesson-107", "lesson-108", "lesson-109", "lesson-110"],
   "Run small Node-style programs with files, arguments and environment variables, and see the order in which synchronous code, promises and I/O complete.",
   "Node.js runs JavaScript with the same single thread and event loop as the browser, but instead of the DOM it offers modules for files, processes and networking. process.argv carries command-line words, process.env carries configuration, and file operations from fs/promises run in the background and resolve later. The academy stand-ins model these APIs so the programs run here.",
   ["Run Event order and predict each line's position first.", "In Arguments and environment, change the args and env values.", "In Files, read a file that does not exist. What error code appears?"],
   ("Which line prints first: a resolved file read, a 0 ms timer, or a plain console.log after both are started?", ["The file read", "The timer", "The plain console.log", "It varies"], 2, "Synchronous code always finishes first."),
   projects=("project-41", "project-42", "project-44"),
   programs=[
    lab("Event order", P, """
const fs = academy.fs({ "data.txt": "hello" });
console.log("1 start");
setTimeout(() => console.log("4 timer"), 0);
fs.readFile("data.txt", "utf8").then((t) => console.log("3 file read:", t));
console.log("2 end of script");
""", "Synchronous lines first, then promise callbacks, then timers."),
    lab("Arguments and environment", P, """
const process = academy.process({ script: "report.js", args: ["sales", "--format=csv"], env: { REGION: "north", DEBUG: "false" } });
const [command, ...options] = process.argv.slice(2);
console.log("command:", command, "| options:", options);
console.log("region:", process.env.REGION, "| debug on?", process.env.DEBUG === "true");
""", "Everything from argv and env arrives as strings."),
    lab("Files", P, """
const fs = academy.fs({ "notes/a.txt": "alpha", "notes/b.txt": "beta" });
(async () => {
  await fs.mkdir("out", { recursive: true });
  await fs.writeFile("out/all.txt", (await Promise.all((await fs.readdir("notes")).map((f) => fs.readFile("notes/" + f, "utf8")))).join("\\n"));
  console.log(fs.tree());
  try { await fs.readFile("missing.txt", "utf8"); } catch (e) { console.log(e.code + ": " + e.message); }
})();
""", "Errors carry codes such as ENOENT that you can check.")]),
 O(85, "REST route builder", ["lesson-112"],
   "Choose a resource and an action and see the method, URL, success status and response shape a well-designed REST API uses.",
   "REST APIs name resources with nouns in URLs and use HTTP methods as the verbs: GET to read, POST to create, PUT or PATCH to update and DELETE to remove. Collections and single items have separate URLs. Each outcome has a standard status code, and consistent shapes make an API predictable for every client.",
   ["Run Routes for a resource and read the table for products.", "Change the resource to orders. What changes and what stays the same?", "In Status codes, try each outcome and explain the code."],
   ("Which request creates a new product?", ["GET /products", "POST /products", "PUT /products", "GET /createProduct"], 1, "POST to the collection creates a new item."),
   projects=("project-45", "project-50"),
   programs=[
    lab("Routes for a resource", P, """
const resource = "products";
const routes = [
  ["GET", "/" + resource, "list (with ?page & ?limit)", 200],
  ["POST", "/" + resource, "create", 201],
  ["GET", "/" + resource + "/:id", "read one", 200],
  ["PATCH", "/" + resource + "/:id", "update some fields", 200],
  ["DELETE", "/" + resource + "/:id", "delete", 204]
];
for (const [m, url, meaning, status] of routes) console.log(m.padEnd(6), url.padEnd(16), String(status), meaning);
""", "Five routes cover the full lifecycle of a resource."),
    lab("Status codes", P, """
const outcomes = { created: 201, "deleted, no body": 204, "invalid input": 400, "not signed in": 401, "not allowed": 403, "no such item": 404, "duplicate": 409, "server bug": 500 };
for (const [outcome, code] of Object.entries(outcomes)) console.log(code, outcome);
""", "Clients decide what to do from the status first.")]),
 O(86, "Request-response lifecycle", ["lesson-111", "lesson-115"],
   "Send requests to a small server and follow each one through parsing, authentication, the handler and the response.",
   "A request arrives with a method, URL, headers and maybe a body. The server parses it, checks who is asking, runs the matching handler and sends one response with a status, headers and a body. Every branch must end with exactly one response; missing or double responses are classic server bugs.",
   ["Run Lifecycle and read the steps for each request.", "Remove the Authorization header from the second request. Where does it stop?", "Send invalid JSON in Body parsing. Which status do you get?"],
   ("A handler sends a 404 and then continues to send a 200. What is the bug?", ["Nothing", "A second response after the first one", "Wrong status", "Missing header"], 1, "Return after sending a response."),
   projects=("project-45", "project-48"),
   programs=[
    lab("Lifecycle", P, """
const server = academy.createServer(async (req, res) => {
  const steps = ["received " + req.method + " " + req.url];
  if (req.url.startsWith("/admin") && req.headers.authorization !== "Bearer demo-admin") { steps.push("auth failed"); res.statusCode = 401; res.end(steps.join(" -> ")); return; }
  steps.push("handler");
  res.setHeader("Content-Type", "text/plain");
  res.end(steps.join(" -> ") + " -> 200");
});
(async () => {
  for (const [url, headers] of [["/products", {}], ["/admin/users", {}], ["/admin/users", { Authorization: "Bearer demo-admin" }]]) {
    const r = await server.request("GET", url, { headers });
    console.log(r.status, r.body);
  }
})();
""", "Each request takes one path and ends with one response."),
    lab("Body parsing", P, """
const server = academy.createServer(async (req, res) => {
  try { const data = JSON.parse(await req.text()); res.statusCode = 201; res.end("created " + data.name); }
  catch { res.statusCode = 400; res.end("invalid JSON"); }
});
(async () => {
  for (const body of ['{"name":"lamp"}', "{name: lamp}"]) { const r = await server.request("POST", "/items", { body }); console.log(r.status, r.body); }
})();
""", "Bad input gets a 400, not a crash.")]),
 O(87, "Middleware execution visualizer", ["lesson-113"],
   "Step a request through a chain of middleware and see the order on the way in and on the way back out, and where an error is caught.",
   "Middleware functions run in order, each deciding whether to pass the request on with next(), answer it, or throw. With async middleware, code after await next() runs on the way back, like the layers of an onion, which is how timing, logging and error handling wrap everything inside them.",
   ["Run Onion and match each in/out pair.", "In Error handling, move the error handler to the end of the chain. Is the error still caught?", "Remove next() from the logger in Onion. What happens to the handler?"],
   ("Middleware A wraps B, which wraps the handler. In which order do their after-next lines run?", ["A then B", "B then A", "Together", "They never run"], 1, "The innermost layer finishes first."),
   projects=("project-45",),
   programs=[
    lab("Onion", P, """
const mw = (name) => async (ctx, next) => { ctx.log.push(name + " in"); await next(); ctx.log.push(name + " out"); };
const handler = async (ctx) => { ctx.log.push("handler"); };
async function run(chain, ctx) { const go = async (i) => { if (i < chain.length) await chain[i](ctx, () => go(i + 1)); }; await go(0); return ctx; }
run([mw("timer"), mw("logger"), mw("auth"), handler], { log: [] }).then((ctx) => console.log(ctx.log.join(" -> ")));
""", "In, in, in, handler, out, out, out."),
    lab("Error handling", P, """
const errors = async (ctx, next) => { try { await next(); } catch (e) { ctx.status = 500; ctx.body = "caught: " + e.message; } };
const boom = async () => { throw new Error("database offline"); };
async function run(chain, ctx) { const go = async (i) => { if (i < chain.length) await chain[i](ctx, () => go(i + 1)); }; await go(0); return ctx; }
run([errors, boom], {}).then((ctx) => console.log(ctx.status, ctx.body));
""", "The error handler must wrap the code it protects.")]),
 O(88, "Database query explorer", ["lesson-114", "lesson-133"],
   "Run SQL against small tables and see which rows each query selects, with parameters filled in safely.",
   "SQL describes which rows you want rather than how to find them: SELECT columns FROM a table WHERE a condition is true, ORDER BY a column, LIMIT the count. INSERT, UPDATE and DELETE change rows, and constraints such as UNIQUE and NOT NULL make the database reject bad data. Placeholders keep user input as data.",
   ["Run Queries and change the WHERE condition.", "In Constraints, insert a duplicate email. What error do you get?", "In Injection, compare the two queries' row counts."],
   ("Which clause filters rows?", ["ORDER BY", "WHERE", "LIMIT", "FROM"], 1, "WHERE keeps rows whose condition is true."),
   projects=("project-46",),
   programs=[
    lab("Queries", P, """
const db = academy.db();
(async () => {
  await db.exec("CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, category TEXT, price REAL)");
  for (const [n, c, p] of [["Desk lamp", "lamps", 34.5], ["Floor lamp", "lamps", 89.99], ["Notebook", "paper", 4.25], ["Desk", "furniture", 210]]) await db.run("INSERT INTO products (name, category, price) VALUES (?, ?, ?)", [n, c, p]);
  console.log(await db.all("SELECT name, price FROM products WHERE price < ? ORDER BY price DESC", [100]));
  console.log(await db.get("SELECT COUNT(*) AS lamps FROM products WHERE category = ?", ["lamps"]));
})();
""", "WHERE filters, ORDER BY sorts, parameters fill the ? marks."),
    lab("Constraints", P, """
const db = academy.db();
(async () => {
  await db.exec("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL)");
  for (const email of ["ada@example.com", "ada@example.com", null]) {
    try { await db.run("INSERT INTO users (email) VALUES (?)", [email]); console.log("inserted", email); }
    catch (e) { console.log(e.message); }
  }
})();
""", "The database itself refuses invalid rows."),
    lab("Injection", P, """
const db = academy.db();
(async () => {
  await db.exec("CREATE TABLE notes (id INTEGER PRIMARY KEY, owner TEXT, text TEXT)");
  await db.run("INSERT INTO notes (owner, text) VALUES (?, ?)", ["ada", "private"]);
  await db.run("INSERT INTO notes (owner, text) VALUES (?, ?)", ["sam", "also private"]);
  const owner = "nobody' OR '1'='1";
  console.log("string-built:", (await db.all("SELECT text FROM notes WHERE owner = '" + owner + "'")).length, "rows");
  console.log("parameterised:", (await db.all("SELECT text FROM notes WHERE owner = ?", [owner])).length, "rows");
})();
""", "Placeholders stop input changing the query.")]),
 O(89, "Unit test assertion lab", ["lesson-116", "lesson-118"],
   "Run small test suites, break the code on purpose and read exactly which assertion failed and why.",
   "A unit test calls a function with known input and asserts on the result. equal compares simple values, deepEqual compares structures and throws checks errors. A good failure message names the test and shows expected and actual values. In test-driven development you write the failing test first, make it pass, then refactor.",
   ["Run Suite and then change the rounding in total(). Which tests fail?", "In Red, green, add the next failing test for Buzz.", "Swap the arguments of an assertion. How does the message change?"],
   ("assert.equal([1], [1]) ...", ["passes", "fails: different array references", "throws a TypeError", "is skipped"], 1, "Use deepEqual for structures."),
   projects=("project-47",),
   programs=[
    lab("Suite", P, """
const { assert } = academy;
const t = academy.tests();
const total = (items) => Math.round(items.reduce((s, i) => s + i.price * i.qty, 0) * 100) / 100;
t.test("adds lines", () => assert.equal(total([{ price: 2.5, qty: 2 }, { price: 1, qty: 1 }]), 6));
t.test("rounds to cents", () => assert.equal(total([{ price: 0.1, qty: 3 }]), 0.3));
t.test("empty cart", () => assert.deepEqual(total([]), 0));
t.run();
""", "Change total() and re-run to see failures."),
    lab("Red, green", P, """
const { assert } = academy;
const fizz = (n) => (n % 3 === 0 ? "Fizz" : String(n));
const t = academy.tests();
t.test("3 is Fizz", () => assert.equal(fizz(3), "Fizz"));
t.test("5 is Buzz", () => assert.equal(fizz(5), "Buzz"));
t.run();
""", "The red test describes the next behaviour to build.")]),
 O(90, "Integration test explorer", ["lesson-117"],
   "Test a small API through real requests with a fresh database for each test, and see which layer a failure comes from.",
   "Integration tests check that parts work together: the router, validation, database and response formatting. They send requests like a client and check status codes and bodies. Each test must start from known data so tests do not affect each other.",
   ["Run API tests. All pass: now break the validation and run again.", "Remove beforeEach. Which test starts failing and why?", "Add a test for a 404 response."],
   ("Why build a fresh app and database for each integration test?", ["Speed", "Tests stay independent of each other's data", "It is required by HTTP", "To use more memory"], 1, "Shared state makes results depend on test order."),
   projects=("project-47", "project-50"),
   programs=[
    lab("API tests", P, """
const { assert } = academy;
async function buildApp() {
  const db = academy.db();
  await db.exec("CREATE TABLE todos (id INTEGER PRIMARY KEY, text TEXT NOT NULL)");
  return academy.createServer(async (req, res) => {
    if (req.method === "POST") {
      const { text } = await req.json();
      if (!text) { res.statusCode = 400; return res.end("{}"); }
      const r = await db.run("INSERT INTO todos (text) VALUES (?)", [text]);
      res.statusCode = 201; return res.end(JSON.stringify({ id: r.lastID, text }));
    }
    res.end(JSON.stringify(await db.all("SELECT * FROM todos")));
  });
}
const t = academy.tests();
let app;
t.beforeEach(async () => { app = await buildApp(); });
t.test("creates a todo", async () => assert.equal((await app.request("POST", "/todos", { body: { text: "Write tests" } })).status, 201));
t.test("rejects empty text", async () => assert.equal((await app.request("POST", "/todos", { body: { text: "" } })).status, 400));
t.test("starts empty", async () => assert.deepEqual((await app.request("GET", "/todos")).json(), []));
t.run();
""", "Requests in, responses out, fresh data each time.")]),
 O(91, "Mock and fixture lab", ["lesson-119"],
   "Replace a payment service and a mailer with test doubles and see which calls each test records.",
   "Test doubles stand in for real dependencies. A stub returns fixed answers, a mock records its calls so the test can check them, and a fake is a working lightweight version. Code that receives its dependencies as parameters can be tested with doubles without sending real emails or charging real cards.",
   ["Run Checkout and read the recorded calls.", "Make the payment stub decline. How many emails are sent?", "Use the factory to create an order for another country."],
   ("Which double records how it was called?", ["Stub", "Mock", "Fixture", "Factory"], 1, "Mocks record calls for verification."),
   projects=("project-47",),
   programs=[
    lab("Checkout", P, """
const { fn } = academy;
async function checkout(order, { pay, mail }) {
  const r = await pay(order.total);
  if (r.ok) await mail(order.email, "Thanks for order " + order.id);
  return r.ok;
}
const pay = fn().mockResolvedValue({ ok: true });
const mail = fn().mockResolvedValue(undefined);
checkout({ id: "A7", total: 25, email: "ada@example.com" }, { pay, mail }).then((ok) => {
  console.log("ok:", ok);
  console.log("pay calls:", JSON.stringify(pay.calls));
  console.log("mail calls:", JSON.stringify(mail.calls));
});
""", "The mocks show exactly what checkout asked for."),
    lab("Factory", P, """
let n = 0;
const makeOrder = (overrides = {}) => ({ id: "ord-" + ++n, status: "paid", country: "CA", items: [{ sku: "pen", qty: 1 }], ...overrides });
console.log(makeOrder());
console.log(makeOrder({ country: "FR" }));
console.log(makeOrder({ items: [] }).items.length);
""", "Valid defaults; each test changes only what matters.")]),
 O(92, "Test coverage explorer", ["lesson-120"],
   "Run a test suite with a simple coverage counter and see which branches the tests never reached.",
   "Coverage tools record which lines and branches ran during the tests. Uncovered code is untested code, so coverage is a useful map of gaps. But covered code is not necessarily well tested: a test can run a line without checking its result.",
   ["Run Branches and find the branch with 0 hits.", "Add a test that reaches it and run again.", "Remove an assertion but keep the call. Does coverage change?"],
   ("100% line coverage guarantees...", ["No bugs", "Every line ran at least once", "Every branch was asserted", "Fast tests"], 1, "Only that the lines ran."),
   projects=("project-47", "project-50"),
   programs=[
    lab("Branches", P, """
const hits = { free: 0, standard: 0, express: 0, invalid: 0 };
function shipping(total, speed) {
  if (speed !== "standard" && speed !== "express") { hits.invalid++; throw new Error("bad speed"); }
  if (total >= 50) { hits.free++; return 0; }
  if (speed === "express") { hits.express++; return 15; }
  hits.standard++; return 5;
}
shipping(60, "standard"); shipping(20, "standard");
const total = Object.keys(hits).length, covered = Object.values(hits).filter(Boolean).length;
console.log(hits);
console.log("branch coverage:", covered + "/" + total, Math.round(covered / total * 100) + "%");
""", "Two branches were never tested.")]),
 O(93, "Regression investigation studio", ["lesson-101", "lesson-120"],
   "Reproduce a reported bug, pin it with a failing test, fix it and confirm the whole suite is green.",
   "A regression is something that used to work and broke. The professional fix has four steps: reproduce it reliably, write a test that fails because of it, change the code until the test passes, and keep the test so the bug cannot return unnoticed. Editors' debuggers and DevTools help with the first step.",
   ["Run Reproduce and read the failing case.", "In Pin and fix, run once with the buggy parse, then with the fix.", "Add another regression test for a price with spaces."],
   ("What should you write before fixing a reported bug?", ["Release notes", "A test that fails because of the bug", "A new feature", "Nothing"], 1, "The test proves the bug and guards the fix."),
   projects=("project-41", "project-50"),
   programs=[
    lab("Reproduce", P, """
const parsePrice = (text) => parseFloat(text.replace("$", ""));
for (const input of ["$12.50", "$1,299.00", "$999"]) console.log(input.padEnd(10), "->", parsePrice(input));
""", "1,299 becomes 1: the comma stops parseFloat."),
    lab("Pin and fix", P, """
const { assert } = academy;
const buggy = (text) => parseFloat(text.replace("$", ""));
const fixed = (text) => Number(text.replace(/[$,\\s]/g, ""));
for (const [label, parsePrice] of [["buggy", buggy], ["fixed", fixed]]) {
  const t = academy.tests({ quiet: true });
  t.test("simple", () => assert.equal(parsePrice("$12.50"), 12.5));
  t.test("regression: thousands separator", () => assert.equal(parsePrice("$1,299.00"), 1299));
  t.run().then((r) => console.log(label, r.passed + " passed, " + r.failed + " failed"));
}
""", "The regression test fails before the fix and passes after.")]),
 O(94, "Input sanitization lab", ["lesson-121"],
   "Type inputs and see how validation, normalisation and context-specific encoding transform them before they reach HTML, URLs or a database.",
   "Untrusted input is validated (does it have the right shape?), normalised (trimmed, consistent case and Unicode form) and then encoded for wherever it is output. HTML text, attributes, URLs and JSON each need different encoding; doing the right one for the context keeps data from being treated as code.",
   ["Run Pipeline with the sample inputs.", "Add your own input with quotes and angle brackets.", "In Allow-list, try names with spaces or accents."],
   ("Which encoding is right for a value placed in a URL query?", ["HTML escaping", "encodeURIComponent", "JSON.stringify", "None"], 1, "Each context has its own encoding."),
   projects=("project-48",),
   programs=[
    lab("Pipeline", P, """
const html = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
for (const raw of ["  Ada  ", '<b onclick="x()">Hi</b>', "Tom & Jerry's"]) {
  const clean = raw.trim().normalize("NFC");
  console.log(JSON.stringify(raw), "->", "html:", html(clean), "| url:", encodeURIComponent(clean));
}
""", "Normalise, then encode for the output context."),
    lab("Allow-list", P, """
const valid = (u) => /^[a-z0-9_]{3,16}$/.test(u.trim().toLowerCase());
for (const u of ["ada_l", "Ada_L", "a", "ada lovelace", "<script>", "zoë"]) console.log(u.padEnd(14), valid(u) ? "accepted" : "rejected");
""", "Describe what is allowed; reject everything else.")]),
 O(95, "XSS prevention explorer", ["lesson-122"],
   "Insert the same hostile string with different DOM APIs and see which ones create live elements and which keep it as text.",
   "Cross-site scripting happens when attacker-controlled text is parsed as HTML. innerHTML, outerHTML and insertAdjacentHTML parse HTML; textContent and createTextNode never do. Links need URL validation, and rich HTML needs a proven sanitiser.",
   ["Run Sinks and compare the element counts.", "Change the hostile string to plain text. Does anything differ?", "In Links, add a mailto: URL to the allow-list."],
   ("Which API is safe for untrusted text?", ["innerHTML", "insertAdjacentHTML", "textContent", "outerHTML"], 2, "textContent never parses HTML."),
   projects=("project-48",),
   programs=[
    lab("Sinks", "<div id=\"a\"></div><div id=\"b\"></div><div id=\"c\"></div>", """
const hostile = '<img src="data:," onerror="void 0"><b>bold</b>';
document.querySelector("#a").textContent = hostile;
document.querySelector("#b").innerHTML = hostile;
document.querySelector("#c").insertAdjacentHTML("beforeend", hostile);
for (const id of ["a", "b", "c"]) console.log(id, "elements created:", document.querySelectorAll("#" + id + " *").length);
""", "Only textContent keeps the string as text."),
    lab("Links", "<ul id=\"l\"></ul>", """
const ok = (u) => { try { return ["https:", "http:"].includes(new URL(u, location.href).protocol); } catch { return false; } };
for (const u of ["https://ada.example", "javascript:alert(1)", " JAVASCRIPT:alert(1)", "data:text/html,hi"]) console.log(u.trim().padEnd(22), ok(u.trim()) ? "allowed" : "blocked");
""", "Parse URLs and allow-list protocols.")]),
 O(96, "Performance measurement lab", ["lesson-102", "lesson-124"],
   "Run a task many times and see the spread of timings, the median and the percentiles instead of a single misleading number.",
   "One timing is noise. Repeated runs show a distribution; the median describes the typical case and high percentiles (p95, p99) the slow experiences users notice. Warm-up runs let the engine optimise first. Marks and measures name spans of work so they appear in DevTools.",
   ["Run Distribution and compare the mean with the median.", "Increase the work size in Compare approaches.", "Add an outlier to the timings in Distribution."],
   ("Which statistic best describes the typical run when one run is very slow?", ["Mean", "Median", "Max", "Sum"], 1, "The median ignores a single outlier."),
   projects=("project-49",),
   programs=[
    lab("Distribution", P, """
const timings = [12, 11, 13, 12, 95, 12, 14, 11, 13, 12];
const s = [...timings].sort((a, b) => a - b);
const pct = (p) => s[Math.max(1, Math.ceil(p / 100 * s.length)) - 1];
console.log("mean", (timings.reduce((a, b) => a + b) / timings.length).toFixed(1), "| median", pct(50), "| p90", pct(90), "| max", s.at(-1));
""", "One 95 ms run lifts the mean but not the median."),
    lab("Compare approaches", P, """
const list = Array.from({ length: 2000 }, (_, i) => "k" + i);
const set = new Set(list);
function median(fn) { const t = []; for (let i = 0; i < 9; i++) { const a = performance.now(); fn(); t.push(performance.now() - a); } return t.sort((x, y) => x - y)[4]; }
const viaArray = median(() => list.filter((k) => list.includes(k)).length);
const viaSet = median(() => list.filter((k) => set.has(k)).length);
console.log("Set is faster:", viaSet < viaArray);
""", "Repeat, take the median, then compare.")]),
 O(97, "Memory and reference explorer", ["lesson-125"],
   "See which references keep objects alive, how a listener leak grows, and how cleanup or a WeakMap releases memory.",
   "JavaScript frees memory automatically once nothing can reach an object. Leaks happen when something long-lived, such as a global array, an event registry or a running timer, keeps a reference to objects you no longer need. Removing listeners, clearing timers and bounding caches keeps memory flat.",
   ["Run Leak and compare the listener counts.", "In Cache, raise the limit. How many entries stay?", "Explain why a WeakMap has no size property."],
   ("A widget adds a listener on open and never removes it. What happens over many opens?", ["Nothing", "Listeners and their data accumulate", "The browser removes them", "An error is thrown"], 1, "Each listener keeps its closure alive."),
   projects=("project-49",),
   programs=[
    lab("Leak", P, """
const registry = new Set();
function open(clean) { const data = new Array(1000).fill(0); const fn = () => data.length; registry.add(fn); return () => { if (clean) registry.delete(fn); }; }
for (let i = 0; i < 20; i++) open(false)();
console.log("without cleanup:", registry.size, "listeners kept");
registry.clear();
for (let i = 0; i < 20; i++) open(true)();
console.log("with cleanup:", registry.size, "listeners kept");
""", "Cleanup removes the reference, so memory can be freed."),
    lab("Cache", P, """
const limit = 3, cache = new Map();
function remember(k, v) { cache.delete(k); cache.set(k, v); if (cache.size > limit) cache.delete(cache.keys().next().value); }
["a", "b", "c", "d", "b", "e"].forEach((k, i) => remember(k, i));
console.log("kept:", [...cache.keys()]);
""", "A bounded cache cannot grow forever.")]),
]
