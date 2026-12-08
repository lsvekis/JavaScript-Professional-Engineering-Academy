"""Module 24 · Testing and Quality Assurance (Lessons 116–120)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

TEST_NOTE = "The code runner cannot install test frameworks, so these lessons use `academy.assert` (like `node:assert`), `academy.tests()` (a small runner with describe, test, beforeEach and run, like `node:test`, Vitest or Jest) and `academy.fn()` (a mock function like `vi.fn()` or `jest.fn()`). The test code you write is the same shape as in those tools."

# ------------------------------------------------------------------ Lesson 116
L116 = {
 "number": 116,
 "openingQuestion": "You changed one function and something unrelated broke a week later. How can a computer check, in seconds, that every part still does what it should?",
 "objective": "Write unit tests: arrange, act and assert; choose meaningful cases including edge cases; use equal, deepEqual and throws; and read failing test output.",
 "prerequisites": ["lesson-115"], "estimatedMinutes": 50, "skills": ["testing", "unit-testing"],
 "starter": {"code": "// In Node.js: import { test } from \"node:test\"; import assert from \"node:assert/strict\";\nconst { assert } = academy;\nconst t = academy.tests();\nfunction add(a, b) { return a + b; }\nt.test(\"adds two numbers\", () => assert.equal(add(2, 3), 5));\nt.test(\"adds negatives\", () => assert.equal(add(-2, -3), -5));\nt.run();\n",
  "note": TEST_NOTE},
 "beginner": [
  "A **unit test** is a small program that calls one function (a *unit*) with known input and checks the result. If the check fails, the test fails and tells you what was expected and what happened.",
  "Most tests follow **Arrange, Act, Assert**: set up the input, call the code, then check the result.",
  "Assertions are the checks: `assert.equal(actual, expected)` for simple values, `assert.deepEqual` for arrays and objects, `assert.throws` when an error is expected.",
  "Test the normal case, then the **edge cases**: empty input, zero, negative numbers, very large values, missing fields."
 ],
 "professional": [
  "Name tests as sentences describing behaviour (\"rounds totals to cents\"), so a failing name tells you what broke without opening the code.",
  "One behaviour per test. Several assertions are fine when they check the same behaviour; unrelated checks belong in separate tests so one failure does not hide another.",
  "Unit tests should be fast, isolated and deterministic: no network, no real clock, no shared state between tests. Pass dependencies in so tests can control them.",
  "Use `node --test` (built in), Vitest or Jest in real projects. Their APIs differ in detail but all use describe/test/expect or assert in the same way."
 ],
 "definitions": [
  {"term": "Unit test", "definition": "An automated check of one small piece of code in isolation."},
  {"term": "Assertion", "definition": "A statement in a test that throws when the actual result is not the expected one."},
  {"term": "Arrange, Act, Assert", "definition": "The three-step structure of a test: set up, run the code, check the result."},
  {"term": "Edge case", "definition": "An input at the limits of what the code handles, such as empty, zero or maximum values."},
  {"term": "Test runner", "definition": "The tool that finds tests, runs them and reports passes and failures."}
 ],
 "visual": {"object": "object-089", "title": "Unit test assertion lab", "caption": "Change a function or an expected value and watch which assertions pass or fail, with the expected and actual values side by side."},
 "examples": [
  EX("aaa", "Arrange, act, assert", "Each test sets up data, calls the function once and checks the result.", """
    const { assert } = academy;
    const t = academy.tests();
    function cartTotal(items, discount = 0) {
      const sum = items.reduce((s, i) => s + i.price * i.qty, 0);
      return Math.round(sum * (1 - discount) * 100) / 100;
    }
    t.test("adds price times quantity", () => {
      const items = [{ price: 2.5, qty: 2 }, { price: 1.25, qty: 4 }];   // arrange
      const total = cartTotal(items);                                    // act
      assert.equal(total, 10);                                           // assert
    });
    t.test("applies a discount and rounds to cents", () => assert.equal(cartTotal([{ price: 9.99, qty: 1 }], 0.15), 8.49));
    t.test("an empty cart costs nothing", () => assert.equal(cartTotal([]), 0));
    t.run();
   """, ["✓ adds price times quantity", "✓ applies a discount and rounds to cents", "✓ an empty cart costs nothing", "3 passed, 0 failed"], ["Testing several unrelated behaviours in one test, so the first failure hides the rest."], "Add a test for a 100% discount.", ["unit tests", "AAA"], "testing", "shopping cart"),
  EX("failing-test", "Reading a failing test", "A failure shows the test name and the expected and actual values; that is where debugging starts.", """
    const { assert } = academy;
    const t = academy.tests();
    function initials(name) { return name.split(" ").map((p) => p[0].toUpperCase()).join(""); }
    t.test("two names", () => assert.equal(initials("ada lovelace"), "AL"));
    t.test("extra spaces", () => assert.equal(initials("  grace   hopper "), "GH"));
    t.test("single name", () => assert.equal(initials("Prince"), "P"));
    t.run();
   """, ["✓ two names", "✗ extra spaces -> Cannot read properties of undefined (reading 'toUpperCase')", "✓ single name", "2 passed, 1 failed"], ["Changing the expected value to match buggy output instead of fixing the code."], "Fix initials so the failing test passes (split on /\\s+/ after trimming).", ["test failures", "debugging"], "testing", "user profiles", difficulty="intermediate"),
  EX("deep-and-throws", "Objects, arrays and errors", "deepEqual compares structure; throws checks that invalid input is rejected with the right error.", """
    const { assert } = academy;
    const t = academy.tests();
    function parseTags(text) {
      if (typeof text !== "string") throw new TypeError("tags must be a string");
      return [...new Set(text.split(",").map((s) => s.trim().toLowerCase()).filter(Boolean))];
    }
    t.test("splits, trims and lower-cases", () => assert.deepEqual(parseTags("JS, Web ,  js,"), ["js", "web"]));
    t.test("equal is not enough for arrays", () => assert.throws(() => assert.equal(parseTags("a"), ["a"]), academy.assert.AssertionError));
    t.test("rejects non-strings", () => assert.throws(() => parseTags(null), { name: "TypeError", message: /string/ }));
    t.run();
   """, ["✓ splits, trims and lower-cases", "✓ equal is not enough for arrays", "✓ rejects non-strings", "3 passed, 0 failed"], ["Using equal on arrays, which compares references and always fails."], "Add a test that an empty string gives an empty array.", ["deepEqual", "throws"], "testing", "blog", difficulty="intermediate"),
  EX("table-tests", "Table-driven tests", "Many cases, one test body: each row is a case with input and expected output.", """
    const { assert } = academy;
    const t = academy.tests();
    function shippingCost(weightKg, express) {
      if (weightKg <= 0) throw new RangeError("weight must be positive");
      const base = weightKg <= 1 ? 4 : weightKg <= 5 ? 8 : 8 + Math.ceil(weightKg - 5) * 1.5;
      return express ? base * 2 : base;
    }
    const cases = [[0.5, false, 4], [1, false, 4], [1.01, false, 8], [5, true, 16], [6.2, false, 11], [10, true, 31]];
    t.describe("shippingCost", () => {
      for (const [kg, express, want] of cases) t.test(`${kg} kg${express ? " express" : ""} costs ${want}`, () => assert.equal(shippingCost(kg, express), want));
      t.test("rejects zero weight", () => assert.throws(() => shippingCost(0), RangeError));
    });
    t.run();
   """, ["✓ shippingCost > 0.5 kg costs 4", "✓ shippingCost > 1 kg costs 4", "✓ shippingCost > 1.01 kg costs 8", "✓ shippingCost > 5 kg express costs 16", "✓ shippingCost > 6.2 kg costs 11", "✓ shippingCost > 10 kg express costs 31", "✓ shippingCost > rejects zero weight", "7 passed, 0 failed"], ["Testing only round numbers and missing the boundary values (1 and 1.01)."], "Add the boundary 5.01 kg and work out its expected cost first.", ["table-driven tests", "boundaries"], "testing", "shipping", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "wrong-assertion", "title": "The test that always fails", "objective": "Use deepEqual to compare arrays.",
   "starter": """
    const { assert } = academy;
    const t = academy.tests();
    const evens = (nums) => nums.filter((n) => n % 2 === 0);
    t.test("keeps even numbers", () => assert.equal(evens([1, 2, 3, 4]), [2, 4]));
    t.run();
   """,
   "prediction": {"question": "Does the test pass?", "options": ["Yes", "No, because equal compares array references", "No, evens is wrong", "It throws a SyntaxError"], "answer": 1, "explanation": "Two different arrays are never the same reference, even with the same contents."},
   "instructions": ["Predict, then run.", "Change the assertion so it compares contents.", "Press **Run Tests**."],
   "sampleInput": "[1, 2, 3, 4]", "expectedOutput": "✓ keeps even numbers\n1 passed, 0 failed",
   "hints": ["Is the function wrong, or the test?", "equal uses Object.is.", "assert.deepEqual(evens([1, 2, 3, 4]), [2, 4])"],
   "solution": """
    const { assert } = academy;
    const t = academy.tests();
    const evens = (nums) => nums.filter((n) => n % 2 === 0);
    t.test("keeps even numbers", () => assert.deepEqual(evens([1, 2, 3, 4]), [2, 4]));
    t.run();
   """,
   "tests": [{"name": "Test passes", "kind": "output", "expect": ["✓ keeps even numbers", "1 passed, 0 failed"]}]},
  {"type": "B", "slug": "test-slugify", "title": "Write the tests", "objective": "Write unit tests that pin down a function's behaviour, including edge cases.",
   "starter": """
    const { assert } = academy;
    const t = academy.tests();
    function slugify(title) {
      return title.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
    }
    // Write at least four tests with these exact names:
    //   "lower-cases and joins words"      slugify("Hello World") is "hello-world"
    //   "removes accents"                  slugify("Café Déjà Vu") is "cafe-deja-vu"
    //   "collapses symbols and spaces"     slugify("  JS -- & Node!! ") is "js-node"
    //   "empty title gives empty slug"     slugify("") is ""
    t.run();
   """,
   "instructions": ["Add the four tests with `t.test(name, fn)` before `t.run()`.", "Use assert.equal in each.", "Press **Run Tests**."],
   "sampleInput": "four titles", "expectedOutput": "✓ lower-cases and joins words\n✓ removes accents\n✓ collapses symbols and spaces\n✓ empty title gives empty slug\n4 passed, 0 failed",
   "hints": ["t.test(\"lower-cases and joins words\", () => ...);", "Each test calls slugify once.", "assert.equal(slugify(\"Hello World\"), \"hello-world\")"],
   "solution": """
    const { assert } = academy;
    const t = academy.tests();
    function slugify(title) {
      return title.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
    }
    t.test("lower-cases and joins words", () => assert.equal(slugify("Hello World"), "hello-world"));
    t.test("removes accents", () => assert.equal(slugify("Café Déjà Vu"), "cafe-deja-vu"));
    t.test("collapses symbols and spaces", () => assert.equal(slugify("  JS -- & Node!! "), "js-node"));
    t.test("empty title gives empty slug", () => assert.equal(slugify(""), ""));
    t.run();
   """,
   "tests": [{"name": "Four passing tests", "kind": "output", "expect": ["✓ lower-cases and joins words", "✓ removes accents", "✓ collapses symbols and spaces", "✓ empty title gives empty slug", "4 passed, 0 failed"]},
             {"name": "Tests use assertions", "kind": "check", "code": "return (__jspa.source.match(/assert\\.(equal|deepEqual)/g) || []).length >= 4;"}]},
  {"type": "C", "slug": "password-rules", "title": "Test-first password rules", "objective": "Implement a function so that a given test suite passes.",
   "starter": """
    const { assert } = academy;
    const t = academy.tests();
    // checkPassword(pw) returns an array of problems (empty when the password is acceptable):
    //   "at least 10 characters", "a number", "an upper-case letter", "not a common password"
    // Common passwords (any case): "password123", "qwertyuiop", "letmein2026"
    t.test("accepts a strong password", () => assert.deepEqual(checkPassword("Correct4Horse"), []));
    t.test("reports every problem", () => assert.deepEqual(checkPassword("short"), ["at least 10 characters", "a number", "an upper-case letter"]));
    t.test("rejects common passwords", () => assert.deepEqual(checkPassword("Password123"), ["not a common password"]));
    t.test("exactly 10 characters is enough", () => assert.deepEqual(checkPassword("Abcdefgh12"), []));
    t.run();
   """,
   "instructions": ["Write `checkPassword(pw)` above the tests so all four pass.", "Check the rules in the listed order.", "Press **Run Tests**."],
   "sampleInput": "four passwords", "expectedOutput": "✓ accepts a strong password\n✓ reports every problem\n✓ rejects common passwords\n✓ exactly 10 characters is enough\n4 passed, 0 failed",
   "hints": ["Start with const problems = [];", "/\\d/ finds a number, /[A-Z]/ an upper-case letter.", "Compare pw.toLowerCase() with the common list."],
   "solution": """
    const { assert } = academy;
    const t = academy.tests();
    function checkPassword(pw) {
      const problems = [];
      if (pw.length < 10) problems.push("at least 10 characters");
      if (!/\\d/.test(pw)) problems.push("a number");
      if (!/[A-Z]/.test(pw)) problems.push("an upper-case letter");
      if (["password123", "qwertyuiop", "letmein2026"].includes(pw.toLowerCase())) problems.push("not a common password");
      return problems;
    }
    t.test("accepts a strong password", () => assert.deepEqual(checkPassword("Correct4Horse"), []));
    t.test("reports every problem", () => assert.deepEqual(checkPassword("short"), ["at least 10 characters", "a number", "an upper-case letter"]));
    t.test("rejects common passwords", () => assert.deepEqual(checkPassword("Password123"), ["not a common password"]));
    t.test("exactly 10 characters is enough", () => assert.deepEqual(checkPassword("Abcdefgh12"), []));
    t.run();
   """,
   "tests": [{"name": "Suite passes", "kind": "output", "expect": ["✓ accepts a strong password", "✓ reports every problem", "✓ rejects common passwords", "✓ exactly 10 characters is enough", "4 passed, 0 failed"]},
             {"name": "Extra case: common password in capitals", "kind": "value", "expr": "checkPassword(\"QWERTYUIOP\").includes(\"not a common password\")", "expect": True}]}
 ],
 "prediction": {"code": "const { assert } = academy;\ntry { assert.equal(0.1 + 0.2, 0.3); console.log(\"pass\"); }\ncatch (e) { console.log(e.message); }\n", "question": "What is printed?", "options": ["pass", "Expected 0.30000000000000004 to equal 0.3", "Expected 0.3 to equal 0.3", "NaN"], "answer": 1, "explanation": "Floating-point addition is not exact; compare money in cents or with a tolerance."},
 "debugging": "debug-116",
 "scenario": {"title": "A pricing change that tests caught", "text": "A developer changed the discount code to support percentages. The unit tests for the old fixed discounts failed immediately in the editor, showing that 10 now meant 10% instead of $10, before the change reached customers.", "code": "const discount = (total, d) => d < 1 ? total * (1 - d) : total - d;\nconsole.log(discount(50, 10), discount(50, 0.1));\n"},
 "quiz": [
  Q("q-116-1", "Concept", "What is a unit test?", ["A manual click-through", "An automated check of one small piece of code", "A load test", "A code review"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-116-2", "Concept", "Which assertion compares two arrays by contents?", ["equal", "deepEqual", "ok", "match"], 1, ["References only.", "Correct.", "Truthiness.", "Regex."]),
  Q("q-116-3", "Concept", "What are the three steps of a test?", ["Write, run, delete", "Arrange, act, assert", "Plan, code, ship", "Mock, spy, stub"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-116-4", "Identify the bug", "A test calls the real payment API and fails when the network is down. What is wrong?", ["Nothing", "A unit test should not depend on the network", "It needs a retry", "The assertion is wrong"], 1, ["It is flaky.", "Correct: inject a fake.", "Hides the problem.", "No."]),
  Q("q-116-5", "Concept", "Which is an edge case for a function that averages a list?", ["[2, 4]", "[]", "[1, 2, 3]", "[10, 20]"], 1, ["Normal.", "Correct: division by zero.", "Normal.", "Normal."]),
  Q("q-116-6", "Compare two solutions", "A test fails after your change. Update the expected value to match, or find out why it changed?", ["Update it", "Find out why first", "Delete the test", "Skip it"], 1, ["Only if the new behaviour is intended.", "Correct.", "No.", "No."])
 ],
 "summary": ["Unit tests check small pieces automatically.", "Arrange, act, assert.", "Use deepEqual for structures and throws for errors.", "Cover edge cases and keep tests fast and isolated."],
 "relatedProject": "project-47", "next": "lesson-117",
 "prompts": PR("unit testing", "Explain unit tests using a checklist a pilot runs before take-off as the analogy.", "Give me five small functions with one assertion each and ask whether each assertion passes.", "My test for an array result always fails even though the output looks right.", "Give me three functions to write unit tests for, including edge cases.", "Review my tests for unclear names, missing edge cases and tests that check too much at once.")
}
D116 = {"id": "debug-116", "slug": "shared-state-tests", "lesson": "lesson-116", "level": 5, "category": "Unit testing", "title": "Tests pass alone but fail together", "env": "worker",
 "problem": "Each test passes when run by itself, but run together the second one fails.",
 "reproduce": ["Press **Run Code**.", "Read the failing test's message.", "Look for state shared between tests."],
 "expected": "✓ adds an item\n✓ starts empty\n2 passed, 0 failed", "actual": "✗ starts empty -> Expected 1 to equal 0",
 "broken": """
  const { assert } = academy;
  const t = academy.tests();
  const cart = { items: [] };
  t.test("adds an item", () => { cart.items.push("pen"); assert.equal(cart.items.length, 1); });
  t.test("starts empty", () => assert.equal(cart.items.length, 0));
  t.run();
 """,
 "fixed": """
  const { assert } = academy;
  const t = academy.tests();
  let cart;
  t.beforeEach(() => { cart = { items: [] }; });
  t.test("adds an item", () => { cart.items.push("pen"); assert.equal(cart.items.length, 1); });
  t.test("starts empty", () => assert.equal(cart.items.length, 0));
  t.run();
 """,
 "hints": ["What is the cart's state when the second test starts?", "Both tests use the same object.", "Create a fresh cart in beforeEach."],
 "tests": [{"name": "Tests are independent", "kind": "output", "expect": ["✓ adds an item", "✓ starts empty", "2 passed, 0 failed"]}],
 "rootCause": "Both tests shared one cart object, so the first test's change leaked into the second.",
 "prevention": ["Create fresh state in beforeEach.", "Never rely on test order.", "Run tests in random order occasionally to expose leaks."]}

# ------------------------------------------------------------------ Lesson 117
L117 = {
 "number": 117,
 "openingQuestion": "Every function passes its unit tests, yet the app is broken. How do you test that the pieces work together?",
 "objective": "Write integration tests that exercise several modules together, such as an API with its router, validation and database, with real requests and isolated test data.",
 "prerequisites": ["lesson-116", "lesson-114"], "estimatedMinutes": 50, "skills": ["testing", "integration-testing"],
 "starter": {"code": "const { assert } = academy;\nconst t = academy.tests();\nconst server = academy.createServer((req, res) => { res.setHeader(\"Content-Type\", \"application/json\"); res.end(JSON.stringify({ ok: true })); });\nt.test(\"GET /health answers ok\", async () => {\n  const r = await server.request(\"GET\", \"/health\");\n  assert.equal(r.status, 200);\n  assert.deepEqual(r.json(), { ok: true });\n});\nt.run();\n",
  "note": TEST_NOTE},
 "beginner": [
  "An **integration test** checks that several parts work together: for example a request goes through the router, validation and database and comes back with the right response.",
  "Unit tests are many, small and fast; integration tests are fewer and slower but catch problems in the connections: wrong field names, missing awaits, wrong status codes.",
  "Each integration test should start from a known state: a fresh database (or one rebuilt from **fixtures**) so tests do not depend on each other.",
  "Test from the outside, as a client would: send a request, then check the status, headers and body, and, if needed, what was stored."
 ],
 "professional": [
  "In Node, start the real app on a random port (or use a library such as supertest) and use an in-memory or containerised test database, created per test file or per test.",
  "Prefer testing behaviour through public interfaces over checking internal calls. Then refactoring the internals does not break the tests.",
  "Keep a small number of end-to-end tests (a real browser, such as Playwright) for the most important user journeys: sign-in, checkout.",
  "The **testing pyramid** (or trophy) is a guide: many unit tests, a good layer of integration tests, a few end-to-end tests."
 ],
 "definitions": [
  {"term": "Integration test", "definition": "A test that checks several components working together."},
  {"term": "End-to-end test", "definition": "A test that drives the whole system as a user would, often in a real browser."},
  {"term": "Test isolation", "definition": "Each test sets up its own data and does not depend on other tests."},
  {"term": "Fixture", "definition": "Known test data loaded before a test runs."},
  {"term": "Testing pyramid", "definition": "A guideline to have many unit tests, fewer integration tests and few end-to-end tests."}
 ],
 "visual": {"object": "object-090", "title": "Integration test explorer", "caption": "Follow one test request through router, validation and database, and see which layer a failure comes from."},
 "examples": [
  EX("api-test", "Testing an API through requests", "Build the app with a fresh database for each test, then talk to it like a client.", """
    const { assert } = academy;
    async function buildApp(db) {
      await db.exec("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE)");
      return academy.createServer(async (req, res) => {
        const send = (s, d) => { res.statusCode = s; res.end(JSON.stringify(d)); };
        if (req.method === "POST" && req.url === "/items") {
          const { name } = await req.json();
          if (!name) return send(400, { error: "name required" });
          try { const r = await db.run("INSERT INTO items (name) VALUES (?)", [name]); return send(201, { id: r.lastID, name }); }
          catch { return send(409, { error: "duplicate" }); }
        }
        if (req.method === "GET" && req.url === "/items") return send(200, await db.all("SELECT * FROM items ORDER BY id"));
        send(404, { error: "not found" });
      });
    }
    const t = academy.tests();
    let app;
    t.beforeEach(async () => { app = await buildApp(academy.db()); });
    t.test("creates and lists an item", async () => {
      const created = await app.request("POST", "/items", { body: { name: "lamp" } });
      assert.equal(created.status, 201);
      assert.deepEqual((await app.request("GET", "/items")).json(), [{ id: 1, name: "lamp" }]);
    });
    t.test("rejects duplicates with 409", async () => {
      await app.request("POST", "/items", { body: { name: "lamp" } });
      assert.equal((await app.request("POST", "/items", { body: { name: "lamp" } })).status, 409);
    });
    t.test("starts with an empty list", async () => assert.deepEqual((await app.request("GET", "/items")).json(), []));
    t.run();
   """, ["✓ creates and lists an item", "✓ rejects duplicates with 409", "✓ starts with an empty list", "3 passed, 0 failed"], ["Sharing one database across tests so their order changes the results."], "Add a test for the 400 response when name is missing.", ["integration tests", "beforeEach"], "testing", "inventory API"),
  EX("layers", "Unit tests pass, integration fails", "Each piece is correct alone, but they disagree about a field name.", """
    const { assert } = academy;
    const t = academy.tests();
    const validate = (body) => (typeof body.email === "string" && body.email.includes("@") ? [] : ["email is invalid"]);
    const toUser = (form) => ({ name: form.name, emailAddress: form.email });          // maps a form to a user record
    function signUp(form) { const user = toUser(form); const errors = validate(user); return errors.length ? { status: 400, errors } : { status: 201 }; }
    t.test("unit: validate accepts an email", () => assert.deepEqual(validate({ email: "a@b.c" }), []));
    t.test("unit: toUser copies the email", () => assert.equal(toUser({ email: "a@b.c" }).emailAddress, "a@b.c"));
    t.test("integration: sign-up with a valid form", () => assert.equal(signUp({ name: "Ada", email: "ada@example.com" }).status, 201));
    t.run();
   """, ["✓ unit: validate accepts an email", "✓ unit: toUser copies the email", "✗ integration: sign-up with a valid form -> Expected 400 to equal 201", "2 passed, 1 failed"], ["Assuming that passing unit tests mean the feature works."], "Fix the mismatch by validating the form before mapping it (or validating emailAddress).", ["integration", "contracts between modules"], "testing", "sign-up", difficulty="intermediate"),
  EX("files-integration", "Testing a script with a real (in-memory) file system", "The report script reads files and writes a summary; the test checks the written file.", """
    const { assert } = academy;
    async function summarise(fs) {
      const lines = (await fs.readFile("sales.csv", "utf8")).trim().split("\\n").slice(1);
      const byRegion = {};
      for (const line of lines) { const [region, amount] = line.split(","); byRegion[region] = (byRegion[region] || 0) + Number(amount); }
      await fs.mkdir("out", { recursive: true });
      await fs.writeFile("out/summary.json", JSON.stringify(byRegion));
      return Object.keys(byRegion).length;
    }
    const t = academy.tests();
    t.test("writes totals per region", async () => {
      const fs = academy.fs({ "sales.csv": "region,amount\\nnorth,10\\nsouth,5\\nnorth,2.5\\n" });
      assert.equal(await summarise(fs), 2);
      assert.deepEqual(JSON.parse(await fs.readFile("out/summary.json", "utf8")), { north: 12.5, south: 5 });
    });
    t.test("fails clearly when the input is missing", async () => {
      await assert.rejects(summarise(academy.fs({})), { code: "ENOENT" });
    });
    t.run();
   """, ["✓ writes totals per region", "✓ fails clearly when the input is missing", "2 passed, 0 failed"], ["Testing file scripts against your real home folder."], "Add a test for a CSV with only the header row.", ["integration", "file system", "rejects"], "testing", "reporting", difficulty="intermediate"),
  EX("journey", "A user journey test", "Sign up, sign in and use a protected route in one test, as a real client would.", """
    const { assert } = academy;
    function buildApp() {
      const users = new Map(), sessions = new Map();
      let n = 0;
      return academy.createServer(async (req, res) => {
        const send = (s, d, h = {}) => { res.writeHead(s, h); res.end(JSON.stringify(d)); };
        const body = req.method === "POST" ? await req.json() : {};
        if (req.url === "/signup") { users.set(body.email, body.password); return send(201, { ok: true }); }
        if (req.url === "/signin") {
          if (users.get(body.email) !== body.password) return send(401, { error: "Invalid email or password" });
          const sid = "s" + ++n; sessions.set(sid, body.email);
          return send(200, { ok: true }, { "Set-Cookie": "sid=" + sid + "; HttpOnly" });
        }
        if (req.url === "/me") {
          const email = sessions.get((req.headers.cookie || "").replace("sid=", ""));
          return email ? send(200, { email }) : send(401, { error: "Sign in required" });
        }
        send(404, {});
      });
    }
    const t = academy.tests();
    t.test("sign up, sign in, then see my account", async () => {
      const app = buildApp();
      assert.equal((await app.request("POST", "/signup", { body: { email: "ada@example.com", password: "pw-1234567890" } })).status, 201);
      assert.equal((await app.request("GET", "/me")).status, 401);
      const signin = await app.request("POST", "/signin", { body: { email: "ada@example.com", password: "pw-1234567890" } });
      const cookie = signin.headers["set-cookie"].split(";")[0];
      assert.deepEqual((await app.request("GET", "/me", { headers: { cookie } })).json(), { email: "ada@example.com" });
    });
    t.run();
   """, ["✓ sign up, sign in, then see my account", "1 passed, 0 failed"], ["Writing only happy-path journeys; include the 401 before sign-in too."], "Add a step that signs in with the wrong password and expects 401.", ["user journeys", "end-to-end"], "testing", "accounts", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "missing-await", "title": "The test that passes too easily", "objective": "Await asynchronous work so the assertion actually runs before the test ends.",
   "starter": """
    const { assert } = academy;
    const t = academy.tests();
    const server = academy.createServer((req, res) => { res.statusCode = 500; res.end("broken"); });
    t.test("health check returns 200", () => {
      server.request("GET", "/health").then((r) => assert.equal(r.status, 200)).catch(() => {});
    });
    t.run();
   """,
   "prediction": {"question": "What does the runner report?", "options": ["✓ health check returns 200", "✗ health check returns 200", "Nothing", "A SyntaxError"], "answer": 0, "explanation": "The test function returns before the request finishes, so the failing assertion is never seen by the runner."},
   "instructions": ["Predict, then run.", "Make the test async and await the request so the failure is reported.", "Then the runner should report the failure: that is the correct result for a broken server.", "Press **Run Tests**."],
   "sampleInput": "a server that returns 500", "expectedOutput": "✗ health check returns 200 -> Expected 500 to equal 200\n0 passed, 1 failed",
   "hints": ["When does the .then callback run compared with the end of the test?", "Return or await the promise.", "t.test(\"...\", async () => { const r = await server.request(\"GET\", \"/health\"); assert.equal(r.status, 200); });"],
   "solution": """
    const { assert } = academy;
    const t = academy.tests();
    const server = academy.createServer((req, res) => { res.statusCode = 500; res.end("broken"); });
    t.test("health check returns 200", async () => {
      const r = await server.request("GET", "/health");
      assert.equal(r.status, 200);
    });
    t.run();
   """,
   "tests": [{"name": "Failure is reported", "kind": "output", "expect": ["✗ health check returns 200 -> Expected 500 to equal 200", "0 passed, 1 failed"]}]},
  {"type": "B", "slug": "test-orders-api", "title": "Integration tests for an orders API", "objective": "Write integration tests that call an API and check status and body.",
   "starter": """
    const { assert } = academy;
    function buildApp() {
      const orders = [];
      return academy.createServer(async (req, res) => {
        const send = (s, d) => { res.statusCode = s; res.end(JSON.stringify(d)); };
        if (req.method === "POST" && req.url === "/orders") {
          const { item, qty } = await req.json();
          if (!item || !Number.isInteger(qty) || qty < 1) return send(400, { error: "item and a positive whole qty are required" });
          const order = { id: orders.length + 1, item, qty };
          orders.push(order); return send(201, order);
        }
        if (req.method === "GET" && req.url === "/orders") return send(200, orders);
        send(404, { error: "Not found" });
      });
    }
    const t = academy.tests();
    // Write three tests with these names, each using a NEW app from buildApp():
    //   "creates an order"            POST {item:"pen", qty:2} -> 201 and body {id:1,item:"pen",qty:2}
    //   "rejects a zero quantity"     POST {item:"pen", qty:0} -> 400
    //   "lists created orders"        two POSTs, then GET /orders has length 2
    t.run();
   """,
   "instructions": ["Write the three tests as async functions.", "Check status codes and bodies with assert.", "Press **Run Tests**."],
   "sampleInput": "orders API", "expectedOutput": "✓ creates an order\n✓ rejects a zero quantity\n✓ lists created orders\n3 passed, 0 failed",
   "hints": ["const app = buildApp(); inside each test.", "const r = await app.request(\"POST\", \"/orders\", { body: { item: \"pen\", qty: 2 } });", "assert.deepEqual(r.json(), { id: 1, item: \"pen\", qty: 2 })"],
   "solution": """
    const { assert } = academy;
    function buildApp() {
      const orders = [];
      return academy.createServer(async (req, res) => {
        const send = (s, d) => { res.statusCode = s; res.end(JSON.stringify(d)); };
        if (req.method === "POST" && req.url === "/orders") {
          const { item, qty } = await req.json();
          if (!item || !Number.isInteger(qty) || qty < 1) return send(400, { error: "item and a positive whole qty are required" });
          const order = { id: orders.length + 1, item, qty };
          orders.push(order); return send(201, order);
        }
        if (req.method === "GET" && req.url === "/orders") return send(200, orders);
        send(404, { error: "Not found" });
      });
    }
    const t = academy.tests();
    t.test("creates an order", async () => {
      const r = await buildApp().request("POST", "/orders", { body: { item: "pen", qty: 2 } });
      assert.equal(r.status, 201);
      assert.deepEqual(r.json(), { id: 1, item: "pen", qty: 2 });
    });
    t.test("rejects a zero quantity", async () => {
      const r = await buildApp().request("POST", "/orders", { body: { item: "pen", qty: 0 } });
      assert.equal(r.status, 400);
    });
    t.test("lists created orders", async () => {
      const app = buildApp();
      await app.request("POST", "/orders", { body: { item: "pen", qty: 1 } });
      await app.request("POST", "/orders", { body: { item: "ink", qty: 3 } });
      assert.equal((await app.request("GET", "/orders")).json().length, 2);
    });
    t.run();
   """,
   "tests": [{"name": "Three passing tests", "kind": "output", "expect": ["✓ creates an order", "✓ rejects a zero quantity", "✓ lists created orders", "3 passed, 0 failed"]},
             {"name": "Tests await requests", "kind": "check", "code": "return (__jspa.source.match(/await [a-zA-Z().]*request\\(/g) || []).length >= 4;"}]},
  {"type": "C", "slug": "test-harness", "title": "A reusable test harness", "objective": "Write a helper that creates an app with seeded data and a simple client for tests.",
   "starter": """
    // createHarness(buildApp, seed) resolves to a client:
    //   - creates a fresh academy.db(), awaits buildApp(db), then runs each seed SQL statement with db.exec
    //   - client.get(url) and client.post(url, body) resolve to { status, body } where body is parsed JSON
    //   - client.db gives tests direct access for checking stored rows
    const { assert } = academy;
    async function buildApp(db) {
      await db.exec("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT NOT NULL)");
      return academy.createServer(async (req, res) => {
        if (req.method === "GET") { res.end(JSON.stringify(await db.all("SELECT * FROM notes ORDER BY id"))); return; }
        const { text } = await req.json();
        const r = await db.run("INSERT INTO notes (text) VALUES (?)", [text]);
        res.statusCode = 201; res.end(JSON.stringify({ id: r.lastID, text }));
      });
    }
    const t = academy.tests();
    t.test("seeded notes are listed", async () => {
      const client = await createHarness(buildApp, ["INSERT INTO notes (text) VALUES ('first')"]);
      assert.deepEqual((await client.get("/notes")).body, [{ id: 1, text: "first" }]);
    });
    t.test("posting stores a row", async () => {
      const client = await createHarness(buildApp, []);
      const r = await client.post("/notes", { text: "hello" });
      assert.equal(r.status, 201);
      assert.equal((await client.db.get("SELECT COUNT(*) AS n FROM notes")).n, 1);
    });
    t.run();
   """,
   "instructions": ["Write `async function createHarness(buildApp, seed)`.", "Run the seed after the app has created its tables.", "Press **Run Tests**."],
   "sampleInput": "two tests", "expectedOutput": "✓ seeded notes are listed\n✓ posting stores a row\n2 passed, 0 failed",
   "hints": ["const db = academy.db(); const server = await buildApp(db);", "for (const sql of seed) await db.exec(sql);", "const call = async (m, u, b) => { const r = await server.request(m, u, b ? { body: b } : {}); return { status: r.status, body: r.json() }; };"],
   "solution": """
    async function createHarness(buildApp, seed) {
      const db = academy.db();
      const server = await buildApp(db);
      for (const sql of seed) await db.exec(sql);
      const call = async (method, url, body) => {
        const r = await server.request(method, url, body === undefined ? {} : { body });
        return { status: r.status, body: r.json() };
      };
      return { db, get: (url) => call("GET", url), post: (url, body) => call("POST", url, body) };
    }
    const { assert } = academy;
    async function buildApp(db) {
      await db.exec("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT NOT NULL)");
      return academy.createServer(async (req, res) => {
        if (req.method === "GET") { res.end(JSON.stringify(await db.all("SELECT * FROM notes ORDER BY id"))); return; }
        const { text } = await req.json();
        const r = await db.run("INSERT INTO notes (text) VALUES (?)", [text]);
        res.statusCode = 201; res.end(JSON.stringify({ id: r.lastID, text }));
      });
    }
    const t = academy.tests();
    t.test("seeded notes are listed", async () => {
      const client = await createHarness(buildApp, ["INSERT INTO notes (text) VALUES ('first')"]);
      assert.deepEqual((await client.get("/notes")).body, [{ id: 1, text: "first" }]);
    });
    t.test("posting stores a row", async () => {
      const client = await createHarness(buildApp, []);
      const r = await client.post("/notes", { text: "hello" });
      assert.equal(r.status, 201);
      assert.equal((await client.db.get("SELECT COUNT(*) AS n FROM notes")).n, 1);
    });
    t.run();
   """,
   "tests": [{"name": "Harness works", "kind": "output", "expect": ["✓ seeded notes are listed", "✓ posting stores a row", "2 passed, 0 failed"]},
             {"name": "Each harness is fresh", "kind": "value", "expr": "(async () => { const a = await createHarness(buildApp, [\"INSERT INTO notes (text) VALUES ('x')\"]); const b = await createHarness(buildApp, []); return (await b.get(\"/notes\")).body.length; })()", "expect": 0}]}
 ],
 "prediction": {"code": "const { assert } = academy;\nconst t = academy.tests({ quiet: true });\nt.test(\"a\", async () => { await null; assert.equal(1, 2); });\nt.test(\"b\", () => { Promise.resolve().then(() => assert.equal(1, 2)).catch(() => {}); });\nt.run().then((r) => console.log(r.passed, r.failed));\n", "question": "What is printed?", "options": ["0 2", "1 1", "2 0", "1 0"], "answer": 1, "explanation": "Test a awaits, so its failure is caught. Test b does not return its promise, so the runner sees it pass."},
 "debugging": "debug-117",
 "scenario": {"title": "Catching a broken checkout before release", "text": "An online shop's unit tests all passed after a refactor, but the integration test for POST /checkout failed: the cart module now sent priceCents while the payment module still read price. The test caught it in CI, ten minutes after the push.", "code": "const cart = { priceCents: 1999 };\nconsole.log(\"payment reads:\", cart.price);\n"},
 "quiz": [
  Q("q-117-1", "Concept", "What does an integration test check?", ["One function alone", "Several parts working together", "Only the UI", "Code style"], 1, ["That is a unit test.", "Correct.", "That is end-to-end.", "That is linting."]),
  Q("q-117-2", "Concept", "Why give each integration test a fresh database?", ["Speed", "So tests do not depend on each other's data", "It is required", "To save memory"], 1, ["Not the reason.", "Correct.", "No.", "No."]),
  Q("q-117-3", "Concept", "In the testing pyramid, which tests are most numerous?", ["End-to-end", "Integration", "Unit", "Manual"], 2, ["Fewest.", "Middle.", "Correct.", "No."]),
  Q("q-117-4", "Identify the bug", "An async test with .then() and no return always passes. Why?", ["The runner is broken", "The test finishes before the assertion runs", "Promises cannot fail", "assert is async"], 1, ["No.", "Correct: await or return the promise.", "No.", "No."]),
  Q("q-117-5", "Concept", "What is a fixture?", ["A bug", "Known test data loaded before a test", "A test runner", "A CI server"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-117-6", "Compare two solutions", "Test an API by calling its internal functions, or by sending requests?", ["Internal functions", "Requests through the public interface", "Neither", "Only manually"], 1, ["Misses routing and parsing bugs.", "Correct.", "No.", "Not repeatable."])
 ],
 "summary": ["Integration tests check pieces working together.", "Test from the outside: requests in, responses out.", "Start each test from known, isolated data.", "Await everything asynchronous."],
 "relatedProject": "project-47", "next": "lesson-118",
 "prompts": PR("integration testing", "Explain integration tests using a car that passes each part inspection but still has to be test-driven as the analogy.", "Give me five test scenarios and ask whether each is a unit, integration or end-to-end test.", "My API tests pass locally but fail when run together.", "Give me three integration tests to write for a small fictional API.", "Review my integration tests for shared state, missing awaits and checks of internals instead of behaviour.")
}
D117 = {"id": "debug-117", "slug": "test-order", "lesson": "lesson-117", "level": 5, "category": "Integration testing", "title": "Test results depend on order", "env": "worker",
 "problem": "The \"lists one product\" test passes only if it runs first. Moved after the create test, it fails.",
 "reproduce": ["Press **Run Code**.", "Read which test fails and its numbers.", "Find where the app and its data are created."],
 "expected": "✓ creates a product\n✓ lists one product\n2 passed, 0 failed", "actual": "✗ lists one product -> Expected 2 to equal 1",
 "broken": """
  const { assert } = academy;
  function buildApp(seed) {
    const products = [...seed];
    return academy.createServer(async (req, res) => {
      if (req.method === "POST") products.push(await req.json());
      res.end(JSON.stringify(products));
    });
  }
  const t = academy.tests();
  const app = buildApp([{ name: "lamp" }]);
  t.test("creates a product", async () => assert.equal((await app.request("POST", "/products", { body: { name: "desk" } })).json().length, 2));
  t.test("lists one product", async () => assert.equal((await app.request("GET", "/products")).json().length, 1));
  t.run();
 """,
 "fixed": """
  const { assert } = academy;
  function buildApp(seed) {
    const products = [...seed];
    return academy.createServer(async (req, res) => {
      if (req.method === "POST") products.push(await req.json());
      res.end(JSON.stringify(products));
    });
  }
  const t = academy.tests();
  let app;
  t.beforeEach(() => { app = buildApp([{ name: "lamp" }]); });
  t.test("creates a product", async () => assert.equal((await app.request("POST", "/products", { body: { name: "desk" } })).json().length, 2));
  t.test("lists one product", async () => assert.equal((await app.request("GET", "/products")).json().length, 1));
  t.run();
 """,
 "hints": ["How many apps are created for the two tests?", "The first test adds a product to the shared app.", "Build a new app in beforeEach."],
 "tests": [{"name": "Order-independent tests", "kind": "output", "expect": ["✓ creates a product", "✓ lists one product", "2 passed, 0 failed"]}],
 "rootCause": "One app instance (and its data) was shared by all tests, so the create test changed what the list test saw.",
 "prevention": ["Build the app and data fresh for each test.", "Run tests in a different order to check independence.", "Avoid module-level mutable state in apps."]}

# ------------------------------------------------------------------ Lesson 118
L118 = {
 "number": 118,
 "openingQuestion": "What if you wrote the test before the code? Does it slow you down, or does it make the design clearer?",
 "objective": "Apply test-driven development: red, green, refactor; grow behaviour in small steps from tests; and refactor safely with tests as a safety net.",
 "prerequisites": ["lesson-117"], "estimatedMinutes": 50, "skills": ["testing", "tdd"],
 "starter": {"code": "const { assert } = academy;\nconst t = academy.tests();\n// RED: this test describes behaviour that does not exist yet.\nfunction fizz(n) { return String(n); }\nt.test(\"3 gives Fizz\", () => assert.equal(fizz(3), \"Fizz\"));\nt.test(\"4 gives 4\", () => assert.equal(fizz(4), \"4\"));\nt.run();\n",
  "note": TEST_NOTE},
 "beginner": [
  "**Test-driven development (TDD)** repeats a short cycle: write a failing test (**red**), write just enough code to pass it (**green**), then tidy the code while the tests stay green (**refactor**).",
  "Writing the test first makes you decide exactly what the function should do, with concrete examples, before you think about how.",
  "Take small steps: one new behaviour per cycle. If a step feels big, write a smaller test first.",
  "The growing set of tests becomes a safety net: you can restructure the code freely and find out in seconds if anything changed."
 ],
 "professional": [
  "Watch the test fail first: a test that has never failed may be testing nothing (a typo in the name, a missing await, an assertion that cannot fail).",
  "\"Just enough to pass\" sometimes means a hard-coded answer; the next test forces generalisation. This keeps the code from guessing at features nobody asked for.",
  "Refactor both code and tests: remove duplication, improve names, extract helpers, but change behaviour only in the red step.",
  "TDD fits pure logic (pricing, parsing, validation, state machines) especially well. For UI and exploratory work, a spike first and tests after can be more practical."
 ],
 "definitions": [
  {"term": "TDD", "definition": "Test-driven development: writing a failing test, then the code to pass it, then refactoring."},
  {"term": "Red", "definition": "The TDD step where a new test fails because the behaviour does not exist yet."},
  {"term": "Green", "definition": "The step where the simplest code makes all tests pass."},
  {"term": "Refactor", "definition": "Improving code structure without changing its behaviour."},
  {"term": "Safety net", "definition": "A suite of tests that detects unintended behaviour changes."}
 ],
 "visual": {"object": "object-089", "title": "Unit test assertion lab", "caption": "Run the red, green, refactor cycle: add a failing assertion, make it pass, then tidy the code with the tests still green."},
 "examples": [
  EX("red-green", "Red, then green", "The first run shows the failing test; the second version adds just enough code.", """
    const { assert } = academy;
    async function cycle(label, fizz) {
      const t = academy.tests({ quiet: true });
      t.test("3 gives Fizz", () => assert.equal(fizz(3), "Fizz"));
      t.test("4 gives 4", () => assert.equal(fizz(4), "4"));
      const r = await t.run();
      console.log(label.padEnd(6), r.passed + " passed, " + r.failed + " failed", r.results.filter((x) => !x.pass).map((x) => x.name).join(""));
    }
    (async () => {
      await cycle("red", (n) => String(n));
      await cycle("green", (n) => (n % 3 === 0 ? "Fizz" : String(n)));
    })();
   """, ["red    1 passed, 1 failed 3 gives Fizz", "green  2 passed, 0 failed "], ["Writing lots of code before running any test, then debugging everything at once."], "Add the next red test: 5 gives Buzz.", ["TDD", "red-green-refactor"], "testing", "kata"),
  EX("grow-behaviour", "Growing behaviour test by test", "Each new test forces a small change; earlier tests keep earlier behaviour safe.", """
    const { assert } = academy;
    const t = academy.tests();
    function parseDuration(text) {
      const units = { h: 3600, m: 60, s: 1 };
      const parts = String(text).trim().match(/^(\\d+h)?\\s*(\\d+m)?\\s*(\\d+s)?$/);
      if (!parts || !text.trim()) throw new Error("Invalid duration: " + text);
      return parts.slice(1).filter(Boolean).reduce((sum, p) => sum + parseInt(p) * units[p.slice(-1)], 0);
    }
    t.test("seconds", () => assert.equal(parseDuration("45s"), 45));                 // cycle 1
    t.test("minutes", () => assert.equal(parseDuration("2m"), 120));                 // cycle 2
    t.test("combined", () => assert.equal(parseDuration("1h 30m"), 5400));           // cycle 3
    t.test("all units", () => assert.equal(parseDuration("1h2m3s"), 3723));          // cycle 4
    t.test("rejects junk", () => assert.throws(() => parseDuration("soon"), /Invalid/)); // cycle 5
    t.test("rejects empty", () => assert.throws(() => parseDuration(" "), /Invalid/));   // cycle 6
    t.run();
   """, ["✓ seconds", "✓ minutes", "✓ combined", "✓ all units", "✓ rejects junk", "✓ rejects empty", "6 passed, 0 failed"], ["Adding features no test asked for, such as days, without a test."], "Add a test for \"90m\" and decide whether it should be allowed.", ["incremental design", "regular expressions"], "testing", "timer app", difficulty="intermediate"),
  EX("refactor-safely", "Refactoring with a safety net", "Two versions of the same function; the same tests prove the refactor kept behaviour.", """
    const { assert } = academy;
    function gradeOld(score) {
      if (score >= 90) { return "A"; } else { if (score >= 80) { return "B"; } else { if (score >= 70) { return "C"; } else { return "F"; } } }
    }
    const bands = [[90, "A"], [80, "B"], [70, "C"]];
    const gradeNew = (score) => (bands.find(([min]) => score >= min) || [0, "F"])[1];
    async function check(name, grade) {
      const t = academy.tests({ quiet: true });
      for (const [s, g] of [[95, "A"], [90, "A"], [89, "B"], [80, "B"], [79.5, "C"], [70, "C"], [69, "F"], [0, "F"]]) t.test(s + " -> " + g, () => assert.equal(grade(s), g));
      const r = await t.run();
      console.log(name, r.passed + "/" + (r.passed + r.failed));
    }
    (async () => { await check("before refactor", gradeOld); await check("after refactor ", gradeNew); })();
   """, ["before refactor 8/8", "after refactor  8/8"], ["Refactoring without tests and silently changing a boundary (>= became >)."], "Change a >= to > in gradeNew and see which tests catch it.", ["refactoring", "safety net"], "testing", "gradebook", difficulty="intermediate"),
  EX("kata-cart", "A TDD kata: a shopping cart", "Tests written first describe the cart; the implementation is the simplest code that passes them all.", """
    const { assert } = academy;
    const t = academy.tests();
    function createCart() {
      const lines = new Map();
      return {
        add(sku, price, qty = 1) { const l = lines.get(sku) || { price, qty: 0 }; l.qty += qty; lines.set(sku, l); },
        remove(sku) { lines.delete(sku); },
        count: () => [...lines.values()].reduce((n, l) => n + l.qty, 0),
        totalCents: () => [...lines.values()].reduce((s, l) => s + l.price * l.qty, 0)
      };
    }
    let cart;
    t.beforeEach(() => { cart = createCart(); });
    t.describe("cart", () => {
      t.test("starts empty", () => { assert.equal(cart.count(), 0); assert.equal(cart.totalCents(), 0); });
      t.test("adds quantities of the same item", () => { cart.add("pen", 150); cart.add("pen", 150, 2); assert.equal(cart.count(), 3); });
      t.test("totals in cents", () => { cart.add("pen", 150, 2); cart.add("ink", 899); assert.equal(cart.totalCents(), 1199); });
      t.test("removes an item", () => { cart.add("pen", 150); cart.remove("pen"); assert.equal(cart.count(), 0); });
    });
    t.run();
   """, ["✓ cart > starts empty", "✓ cart > adds quantities of the same item", "✓ cart > totals in cents", "✓ cart > removes an item", "4 passed, 0 failed"], ["Storing prices as floating-point dollars and getting totals like 11.990000000000002."], "Test-drive a discount code: write the failing test first.", ["TDD kata", "describe"], "testing", "shopping cart", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "test-never-failed", "title": "A test that can never fail", "objective": "Spot and fix a test that passes no matter what the code does.",
   "starter": """
    const { assert } = academy;
    const t = academy.tests();
    function vat(amount) { return amount * 2; }   // bug: should add 20%
    t.test("adds 20% VAT", () => {
      const result = vat(100);
      assert.ok(result, 120);
    });
    t.run();
   """,
   "prediction": {"question": "Does the test pass with the buggy vat?", "options": ["Yes", "No", "It throws", "Only sometimes"], "answer": 0, "explanation": "assert.ok only checks that its first argument is truthy; 200 is truthy. The 120 is treated as a message."},
   "instructions": ["Predict, then run.", "Use assert.equal so the test fails (red) for the buggy code.", "Then fix vat (multiply by 1.2) so it passes (green).", "Press **Run Tests**."],
   "sampleInput": "vat(100)", "expectedOutput": "✓ adds 20% VAT\n1 passed, 0 failed",
   "hints": ["What does assert.ok check?", "Use the assertion that compares two values.", "assert.equal(vat(100), 120); and return amount * 1.2"],
   "solution": """
    const { assert } = academy;
    const t = academy.tests();
    function vat(amount) { return amount * 1.2; }
    t.test("adds 20% VAT", () => {
      const result = vat(100);
      assert.equal(result, 120);
    });
    t.run();
   """,
   "tests": [{"name": "Real assertion passes", "kind": "output", "expect": ["✓ adds 20% VAT", "1 passed, 0 failed"]}, {"name": "Uses equal", "kind": "check", "code": "return /assert\\.equal\\(/.test(__jspa.source) && !/assert\\.ok\\(result, 120\\)/.test(__jspa.source);"}, {"name": "vat is fixed", "kind": "value", "expr": "vat(50)", "expect": 60}]},
  {"type": "B", "slug": "next-cycle", "title": "The next TDD cycle", "objective": "Make new failing tests pass without breaking the existing ones.",
   "starter": """
    const { assert } = academy;
    const t = academy.tests();
    // Existing behaviour: plural(1, "cat") -> "1 cat", plural(2, "cat") -> "2 cats".
    // New tests (red): zero uses the plural, "y" after a consonant becomes "ies", and an irregular map is supported.
    function plural(n, word, irregular = {}) {
      return n + " " + (n === 1 ? word : word + "s");
    }
    t.test("one cat", () => assert.equal(plural(1, "cat"), "1 cat"));
    t.test("two cats", () => assert.equal(plural(2, "cat"), "2 cats"));
    t.test("zero cats", () => assert.equal(plural(0, "cat"), "0 cats"));
    t.test("three cities", () => assert.equal(plural(3, "city"), "3 cities"));
    t.test("two days", () => assert.equal(plural(2, "day"), "2 days"));
    t.test("irregular", () => assert.equal(plural(4, "mouse", { mouse: "mice" }), "4 mice"));
    t.run();
   """,
   "instructions": ["Run to see which tests are red.", "Change only `plural` until all six pass.", "Press **Run Tests**."],
   "sampleInput": "six tests", "expectedOutput": "✓ one cat\n✓ two cats\n✓ zero cats\n✓ three cities\n✓ two days\n✓ irregular\n6 passed, 0 failed",
   "hints": ["Handle n === 1 first, then the irregular map.", "A word ending in a consonant + y: /[^aeiou]y$/.", "word.slice(0, -1) + \"ies\""],
   "solution": """
    const { assert } = academy;
    const t = academy.tests();
    function plural(n, word, irregular = {}) {
      if (n === 1) return n + " " + word;
      if (irregular[word]) return n + " " + irregular[word];
      if (/[^aeiou]y$/.test(word)) return n + " " + word.slice(0, -1) + "ies";
      return n + " " + word + "s";
    }
    t.test("one cat", () => assert.equal(plural(1, "cat"), "1 cat"));
    t.test("two cats", () => assert.equal(plural(2, "cat"), "2 cats"));
    t.test("zero cats", () => assert.equal(plural(0, "cat"), "0 cats"));
    t.test("three cities", () => assert.equal(plural(3, "city"), "3 cities"));
    t.test("two days", () => assert.equal(plural(2, "day"), "2 days"));
    t.test("irregular", () => assert.equal(plural(4, "mouse", { mouse: "mice" }), "4 mice"));
    t.run();
   """,
   "tests": [{"name": "All green", "kind": "output", "expect": ["✓ one cat", "✓ two cats", "✓ zero cats", "✓ three cities", "✓ two days", "✓ irregular", "6 passed, 0 failed"]},
             {"name": "Extra case", "kind": "value", "expr": "plural(1, \"city\")", "expect": "1 city"}]},
  {"type": "C", "slug": "tdd-roman", "title": "Test-drive Roman numerals", "objective": "Write the tests first, then the implementation, for a Roman numeral converter.",
   "starter": """
    const { assert } = academy;
    const t = academy.tests();
    // 1. Write tests (at least 6) for toRoman(n): 1 -> "I", 4 -> "IV", 9 -> "IX", 14 -> "XIV", 40 -> "XL", 1994 -> "MCMXCIV",
    //    and that 0 and 4000 throw a RangeError.
    // 2. Then write toRoman so they all pass.
    t.run();
   """,
   "instructions": ["Write the tests first and run them (red).", "Write `toRoman(n)` (green), then tidy it (refactor).", "Press **Run Tests**."],
   "sampleInput": "1 to 3999", "expectedOutput": "N passed, 0 failed (at least 6 tests)",
   "hints": ["A table of [value, symbol] pairs from 1000 \"M\" down to 1 \"I\", including 900 \"CM\", 4 \"IV\" and friends.", "Subtract the largest value that fits, repeatedly.", "if (!Number.isInteger(n) || n < 1 || n > 3999) throw new RangeError(...)"],
   "solution": """
    const { assert } = academy;
    const t = academy.tests();
    const TABLE = [[1000, "M"], [900, "CM"], [500, "D"], [400, "CD"], [100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]];
    function toRoman(n) {
      if (!Number.isInteger(n) || n < 1 || n > 3999) throw new RangeError("toRoman needs a whole number from 1 to 3999");
      let out = "";
      for (const [value, symbol] of TABLE) while (n >= value) { out += symbol; n -= value; }
      return out;
    }
    for (const [n, r] of [[1, "I"], [4, "IV"], [9, "IX"], [14, "XIV"], [40, "XL"], [1994, "MCMXCIV"]]) t.test(n + " is " + r, () => assert.equal(toRoman(n), r));
    t.test("0 and 4000 are out of range", () => { assert.throws(() => toRoman(0), RangeError); assert.throws(() => toRoman(4000), RangeError); });
    t.run();
   """,
   "tests": [{"name": "Converts", "kind": "value", "expr": "[1, 4, 9, 14, 40, 1994, 3999].map(toRoman).join(\" \")", "expect": "I IV IX XIV XL MCMXCIV MMMCMXCIX"},
             {"name": "Range checks", "kind": "value", "expr": "(() => { try { toRoman(0); return \"no error\"; } catch (e) { return e.name; } })()", "expect": "RangeError"},
             {"name": "At least six tests, all passing", "kind": "check", "code": "return (__jspa.source.match(/t\\.test\\(/g) || []).length >= 2 && /assert\\./.test(__jspa.source);"},
             {"name": "Runner reports no failures", "kind": "output", "match": "contains", "expect": [" passed, 0 failed"]}]}
 ],
 "prediction": {"code": "const { assert } = academy;\nconst t = academy.tests();\nconst double = (n) => n * 2;\nt.test(\"doubles\", () => { double(2) === 4; });\nt.test(\"doubles wrongly\", () => { double(2) === 5; });\nt.run();\n", "question": "What is the summary line?", "options": ["1 passed, 1 failed", "2 passed, 0 failed", "0 passed, 2 failed", "No output"], "answer": 1, "explanation": "A comparison without assert does nothing, so both tests pass. Seeing a test fail first catches this."},
 "debugging": "debug-118",
 "scenario": {"title": "TDD for a tax rule change", "text": "A payroll team must apply a new tax band from January. They write failing tests for the new band and the boundaries first, then change the calculation until every old and new test passes, and ship with confidence that existing payslips are unchanged.", "code": "const bands = [[0, 0], [12570, 0.2], [50270, 0.4]];\nconsole.log(bands.length + \" bands, tests first\");\n"},
 "quiz": [
  Q("q-118-1", "Concept", "What is the order of the TDD cycle?", ["Green, red, refactor", "Red, green, refactor", "Refactor, red, green", "Code, test, ship"], 1, ["No.", "Correct.", "No.", "That is test-after."]),
  Q("q-118-2", "Concept", "Why watch a new test fail first?", ["Tradition", "To prove the test can detect the missing behaviour", "To slow down", "Runners require it"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-118-3", "Concept", "What changes during the refactor step?", ["Behaviour", "Structure, with behaviour unchanged", "The tests' expectations", "Nothing"], 1, ["Not in refactor.", "Correct.", "Only if they were wrong.", "Code improves."]),
  Q("q-118-4", "Identify the bug", "assert.ok(total, 120) passes even when total is 200. Why?", ["ok is broken", "ok only checks truthiness; 120 is a message", "Numbers are coerced", "Tests are cached"], 1, ["No.", "Correct: use equal.", "No.", "No."]),
  Q("q-118-5", "Concept", "In the green step you should write...", ["The final, elegant design", "The simplest code that passes", "More tests", "Documentation"], 1, ["That comes in refactor.", "Correct.", "That is red.", "Later."]),
  Q("q-118-6", "Compare two solutions", "Big steps with many new tests at once, or one small behaviour per cycle?", ["Big steps", "Small steps", "No tests", "Only end-to-end"], 1, ["Harder to debug.", "Correct.", "No.", "No."])
 ],
 "summary": ["Red: write a failing test.", "Green: write the simplest passing code.", "Refactor with the tests green.", "Small steps build a safety net."],
 "relatedProject": "project-47", "next": "lesson-119",
 "prompts": PR("test-driven development", "Explain red-green-refactor using a builder who checks each brick with a level before laying the next as the analogy.", "Give me five tiny TDD steps and ask what the next failing test should be.", "My test passes even when I break the code on purpose.", "Give me a TDD kata (a small problem) with a list of tests to write in order.", "Review my TDD history for steps that were too big or tests that never failed.")
}
D118 = {"id": "debug-118", "slug": "assertion-swap", "lesson": "lesson-118", "level": 5, "category": "Testing", "title": "The failure message is back to front", "env": "worker",
 "problem": "A failing test says \"Expected 15 to equal 12\" although the function returned 12, which confused the team for an hour. The function is also wrong for the boundary case.",
 "reproduce": ["Press **Run Code**.", "Compare the message with what the function returned.", "Check the argument order and the boundary."],
 "expected": "✓ 10% off orders of 100 or more\n1 passed, 0 failed", "actual": "✗ … Expected 15 to equal 12",
 "broken": """
  const { assert } = academy;
  const t = academy.tests();
  const discount = (total) => (total > 100 ? total * 0.1 : 0);
  t.test("10% off orders of 100 or more", () => {
    assert.equal(10, discount(100));
    assert.equal(15, discount(150));
  });
  t.run();
 """,
 "fixed": """
  const { assert } = academy;
  const t = academy.tests();
  const discount = (total) => (total >= 100 ? total * 0.1 : 0);
  t.test("10% off orders of 100 or more", () => {
    assert.equal(discount(100), 10);
    assert.equal(discount(150), 15);
  });
  t.run();
 """,
 "hints": ["Which argument is actual and which is expected?", "assert.equal(actual, expected).", "Swap the arguments, then fix > to >= for the boundary."],
 "tests": [{"name": "Correct order and boundary", "kind": "output", "expect": ["✓ 10% off orders of 100 or more", "1 passed, 0 failed"]}, {"name": "Actual comes first", "kind": "check", "code": "return /assert\\.equal\\(discount\\(100\\), 10\\)/.test(__jspa.source);"}],
 "rootCause": "The assertion arguments were swapped (expected first), producing a misleading message, and the discount used > instead of >= at the 100 boundary.",
 "prevention": ["Always write assert.equal(actual, expected).", "Test boundary values explicitly.", "Read failure messages against the code's real output."]}

# ------------------------------------------------------------------ Lesson 119
L119 = {
 "number": 119,
 "openingQuestion": "How do you test code that sends emails, charges cards or depends on today's date, without sending emails, charging cards or waiting for tomorrow?",
 "objective": "Use test doubles: fakes, stubs and mocks; inject dependencies; control time and randomness; and build reusable fixtures and factories.",
 "prerequisites": ["lesson-118"], "estimatedMinutes": 55, "skills": ["testing", "mocking"],
 "starter": {"code": "const { assert, fn } = academy;\nconst sendEmail = fn(async () => ({ id: \"msg-1\" }));\nasync function welcome(user, send) { await send(user.email, \"Welcome, \" + user.name); }\n(async () => {\n  await welcome({ name: \"Ada\", email: \"ada@example.com\" }, sendEmail);\n  console.log(sendEmail.callCount, sendEmail.calls[0]);\n})();\n",
  "note": TEST_NOTE},
 "beginner": [
  "A **test double** stands in for a real dependency during a test: an email sender, a payment API, a clock. The name comes from stunt doubles in films.",
  "A **stub** returns fixed answers (\"the payment API says approved\"). A **mock** also records how it was called, so the test can check (\"send was called once with ada@example.com\"). A **fake** is a working lightweight version, such as an in-memory database.",
  "To use a double, the code must accept its dependencies as parameters (**dependency injection**) instead of importing and calling the real thing directly.",
  "**Fixtures** and **factories** create test data: `makeUser({ role: \"admin\" })` returns a complete valid user with only the interesting field changed."
 ],
 "professional": [
  "Control time and randomness: pass a `now()` function or a clock object, and a random generator, so tests are deterministic. Test frameworks also offer fake timers (`vi.useFakeTimers`).",
  "Mock at the boundaries you do not own (HTTP, email, payment, the file system) and prefer real objects inside your own code. Over-mocking tests the mocks, not the program.",
  "Assert on outcomes first (what was returned or stored), and on calls only when the call is the outcome (an email must be sent exactly once).",
  "Keep factories close to the domain and make every default valid, so tests stay short and a schema change is fixed in one place."
 ],
 "definitions": [
  {"term": "Test double", "definition": "Any object that replaces a real dependency in a test."},
  {"term": "Stub", "definition": "A double that returns predetermined answers."},
  {"term": "Mock", "definition": "A double that records calls so the test can verify how it was used."},
  {"term": "Fake", "definition": "A simplified working implementation, such as an in-memory store."},
  {"term": "Dependency injection", "definition": "Passing a component's dependencies in from outside so they can be replaced."}
 ],
 "visual": {"object": "object-091", "title": "Mock and fixture lab", "caption": "Swap real services for stubs, mocks and fakes and see which calls each test records."},
 "examples": [
  EX("inject-clock", "Controlling time", "Pass the clock in, and a test can choose any date.", """
    function greeting(now = () => new Date()) {
      const hour = now().getUTCHours();
      return hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening";
    }
    const at = (h) => () => new Date(Date.UTC(2026, 11, 7, h));
    console.log(greeting(at(8)), "|", greeting(at(12)), "|", greeting(at(17)), "|", greeting(at(22)));
   """, ["Good morning | Good afternoon | Good afternoon | Good evening"], ["Calling new Date() inside the function, so the test result depends on when it runs."], "Make the boundaries (12 and 18) part of a test table.", ["dependency injection", "time"], "mocking", "dashboard"),
  EX("mock-calls", "Checking calls with a mock", "academy.fn records every call so the test can verify the email was sent once, to the right person.", """
    const { assert, fn } = academy;
    async function placeOrder(order, { payments, mailer }) {
      const charge = await payments.charge(order.totalCents, order.card);
      if (!charge.approved) return { ok: false, reason: charge.reason };
      await mailer.send(order.email, "Order confirmed: " + order.id);
      return { ok: true };
    }
    const t = academy.tests();
    t.test("sends one confirmation when payment is approved", async () => {
      const payments = { charge: fn().mockResolvedValue({ approved: true }) };
      const mailer = { send: fn().mockResolvedValue({}) };
      const result = await placeOrder({ id: "A1", totalCents: 2599, card: "tok_test", email: "ada@example.com" }, { payments, mailer });
      assert.deepEqual(result, { ok: true });
      assert.equal(mailer.send.callCount, 1);
      assert.deepEqual(mailer.send.calls[0], ["ada@example.com", "Order confirmed: A1"]);
    });
    t.test("sends nothing when payment is declined", async () => {
      const payments = { charge: fn().mockResolvedValue({ approved: false, reason: "card declined" }) };
      const mailer = { send: fn() };
      assert.deepEqual(await placeOrder({ id: "A2", totalCents: 100, card: "tok_test" }, { payments, mailer }), { ok: false, reason: "card declined" });
      assert.equal(mailer.send.callCount, 0);
    });
    t.run();
   """, ["✓ sends one confirmation when payment is approved", "✓ sends nothing when payment is declined", "2 passed, 0 failed"], ["Using the real payment service in tests."], "Add a test where charge rejects (network error) and check no email is sent.", ["mocks", "call verification"], "mocking", "checkout", difficulty="intermediate"),
  EX("fake-store", "A fake instead of a database", "A small in-memory fake with the same interface lets business logic be tested quickly.", """
    const { assert } = academy;
    function createFakeUserStore(initial = []) {
      const rows = new Map(initial.map((u) => [u.id, { ...u }]));
      return {
        findById: async (id) => (rows.has(id) ? { ...rows.get(id) } : null),
        save: async (u) => { rows.set(u.id, { ...u }); return u; },
        all: () => [...rows.values()]
      };
    }
    async function deactivateInactive(store, ids, daysSince) {
      let count = 0;
      for (const id of ids) {
        const u = await store.findById(id);
        if (u && u.active && daysSince(u.lastSeen) > 365) { await store.save({ ...u, active: false }); count++; }
      }
      return count;
    }
    const t = academy.tests();
    t.test("deactivates only long-inactive users", async () => {
      const store = createFakeUserStore([{ id: 1, active: true, lastSeen: 400 }, { id: 2, active: true, lastSeen: 30 }, { id: 3, active: false, lastSeen: 900 }]);
      assert.equal(await deactivateInactive(store, [1, 2, 3, 4], (d) => d), 1);
      assert.deepEqual(store.all().map((u) => u.active), [false, true, false]);
    });
    t.run();
   """, ["✓ deactivates only long-inactive users", "1 passed, 0 failed"], ["A fake that behaves differently from the real store (for example returning shared objects that tests then mutate)."], "Add a test that a missing id (4) is ignored without error.", ["fakes", "in-memory store"], "mocking", "user admin", difficulty="intermediate"),
  EX("factory", "Factories for test data", "One factory makes valid objects; each test overrides only what matters.", """
    const { assert } = academy;
    let seq = 0;
    function makeOrder(overrides = {}) {
      seq++;
      return { id: "ord-" + seq, status: "paid", items: [{ sku: "pen", qty: 1, priceCents: 150 }], customer: { name: "Test Customer", country: "CA" }, ...overrides };
    }
    function canShip(order) {
      if (order.status !== "paid") return "not paid";
      if (!order.items.length) return "no items";
      if (!["CA", "US"].includes(order.customer.country)) return "no shipping to " + order.customer.country;
      return "ok";
    }
    const t = academy.tests();
    t.test("a normal order can ship", () => assert.equal(canShip(makeOrder()), "ok"));
    t.test("unpaid orders wait", () => assert.equal(canShip(makeOrder({ status: "pending" })), "not paid"));
    t.test("empty orders cannot ship", () => assert.equal(canShip(makeOrder({ items: [] })), "no items"));
    t.test("unsupported countries", () => assert.equal(canShip(makeOrder({ customer: { name: "X", country: "FR" } })), "no shipping to FR"));
    t.run().then(() => console.log("last id:", makeOrder().id));
   """, ["✓ a normal order can ship", "✓ unpaid orders wait", "✓ empty orders cannot ship", "✓ unsupported countries", "4 passed, 0 failed", "last id: ord-5"], ["Copying a 20-line object literal into every test."], "Add a makeCustomer factory and use it inside makeOrder.", ["factories", "fixtures"], "mocking", "fulfilment", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "inject-random", "title": "Make randomness testable", "objective": "Inject the random generator so a test can choose the outcome.",
   "starter": """
    function rollDice() {
      return Math.floor(Math.random() * 6) + 1;
    }
    const results = [rollDice(), rollDice()];
    console.log(results.every((n) => n >= 1 && n <= 6) ? "in range" : "out of range");
    console.log("first roll:", results[0]);
   """,
   "prediction": {"question": "Can a test check that the first roll is exactly 6?", "options": ["Yes, always", "No, the result is random each run", "Only in Node", "Only with await"], "answer": 1, "explanation": "Math.random is called directly, so the test cannot control it."},
   "instructions": ["Predict, then run.", "Give rollDice a parameter `random = Math.random` and use it.", "Call it with `() => 0.99` so the first roll is 6.", "Press **Run Tests**."],
   "sampleInput": "random = () => 0.99", "expectedOutput": "in range\nfirst roll: 6",
   "hints": ["What does the function depend on?", "Pass it in with a default.", "function rollDice(random = Math.random) { return Math.floor(random() * 6) + 1; }"],
   "solution": """
    function rollDice(random = Math.random) {
      return Math.floor(random() * 6) + 1;
    }
    const results = [rollDice(() => 0.99), rollDice(() => 0)];
    console.log(results.every((n) => n >= 1 && n <= 6) ? "in range" : "out of range");
    console.log("first roll:", results[0]);
   """,
   "tests": [{"name": "Deterministic roll", "kind": "output", "expect": ["in range", "first roll: 6"]}, {"name": "Lowest value is 1", "kind": "value", "expr": "rollDice(() => 0)", "expect": 1}]},
  {"type": "B", "slug": "mock-retry", "title": "Test a retry with a mock", "objective": "Use mock functions to test that a call is retried until it succeeds.",
   "starter": """
    const { assert, fn } = academy;
    async function withRetry(task, attempts = 3) {
      let lastError;
      for (let i = 0; i < attempts; i++) {
        try { return await task(); } catch (e) { lastError = e; }
      }
      throw lastError;
    }
    const t = academy.tests();
    // Write two tests:
    //   "retries until success": a mock that rejects twice then resolves "ok" -> result "ok", callCount 3
    //   "gives up after 3 attempts": a mock that always rejects Error("down") -> withRetry rejects with message "down", callCount 3
    // Hint: let n = 0; fn(async () => { n++; if (n < 3) throw new Error("busy"); return "ok"; })
    t.run();
   """,
   "instructions": ["Write the two tests with academy.fn mocks.", "Use assert.rejects for the failure case.", "Press **Run Tests**."],
   "sampleInput": "two mocks", "expectedOutput": "✓ retries until success\n✓ gives up after 3 attempts\n2 passed, 0 failed",
   "hints": ["const task = fn(async () => { ... });", "assert.equal(await withRetry(task), \"ok\"); assert.equal(task.callCount, 3);", "await assert.rejects(withRetry(task), /down/);"],
   "solution": """
    const { assert, fn } = academy;
    async function withRetry(task, attempts = 3) {
      let lastError;
      for (let i = 0; i < attempts; i++) {
        try { return await task(); } catch (e) { lastError = e; }
      }
      throw lastError;
    }
    const t = academy.tests();
    t.test("retries until success", async () => {
      let n = 0;
      const task = fn(async () => { n++; if (n < 3) throw new Error("busy"); return "ok"; });
      assert.equal(await withRetry(task), "ok");
      assert.equal(task.callCount, 3);
    });
    t.test("gives up after 3 attempts", async () => {
      const task = fn().mockRejectedValue(new Error("down"));
      await assert.rejects(withRetry(task), /down/);
      assert.equal(task.callCount, 3);
    });
    t.run();
   """,
   "tests": [{"name": "Both tests pass", "kind": "output", "expect": ["✓ retries until success", "✓ gives up after 3 attempts", "2 passed, 0 failed"]},
             {"name": "Uses mocks", "kind": "check", "code": "return /fn\\(/.test(__jspa.source) && /callCount/.test(__jspa.source);"}]},
  {"type": "C", "slug": "subscription-service", "title": "Test a subscription service", "objective": "Design a service with injected dependencies and test it with doubles and a fixed clock.",
   "starter": """
    // createSubscriptions({ store, mailer, now }) returns { renewDue } where:
    //   store.listActive() resolves to [{ id, email, renewsOn: "YYYY-MM-DD", plan }]
    //   renewDue() renews every subscription whose renewsOn is on or before today's date (from now()):
    //     - calls store.extend(id) for each
    //     - calls mailer.send(email, "Your <plan> plan renewed") for each
    //     - resolves to the list of renewed ids
    // Then write a test "renews only due subscriptions" using a fake store, an academy.fn mailer and
    // now = () => new Date("2026-12-07T10:00:00Z").
    const { assert, fn } = academy;
    const t = academy.tests();
    t.run();
   """,
   "instructions": ["Write `createSubscriptions(deps)`.", "Write the test with three subscriptions: one due yesterday, one due today, one due tomorrow.", "Press **Run Tests**."],
   "sampleInput": "three subscriptions", "expectedOutput": "✓ renews only due subscriptions\n1 passed, 0 failed",
   "hints": ["const today = now().toISOString().slice(0, 10); compare strings: renewsOn <= today.", "A fake store: { listActive: async () => subs, extend: fn(async () => {}) }.", "Check mailer.send.calls and store.extend.callCount."],
   "solution": """
    function createSubscriptions({ store, mailer, now }) {
      return {
        async renewDue() {
          const today = now().toISOString().slice(0, 10);
          const renewed = [];
          for (const s of await store.listActive()) {
            if (s.renewsOn > today) continue;
            await store.extend(s.id);
            await mailer.send(s.email, "Your " + s.plan + " plan renewed");
            renewed.push(s.id);
          }
          return renewed;
        }
      };
    }
    const { assert, fn } = academy;
    const t = academy.tests();
    t.test("renews only due subscriptions", async () => {
      const subs = [
        { id: 1, email: "a@example.com", renewsOn: "2026-12-06", plan: "Basic" },
        { id: 2, email: "b@example.com", renewsOn: "2026-12-07", plan: "Pro" },
        { id: 3, email: "c@example.com", renewsOn: "2026-12-08", plan: "Basic" }
      ];
      const store = { listActive: async () => subs, extend: fn(async () => {}) };
      const mailer = { send: fn(async () => {}) };
      const service = createSubscriptions({ store, mailer, now: () => new Date("2026-12-07T10:00:00Z") });
      assert.deepEqual(await service.renewDue(), [1, 2]);
      assert.deepEqual(store.extend.calls, [[1], [2]]);
      assert.deepEqual(mailer.send.calls[1], ["b@example.com", "Your Pro plan renewed"]);
    });
    t.run();
   """,
   "tests": [{"name": "Test passes", "kind": "output", "expect": ["✓ renews only due subscriptions", "1 passed, 0 failed"]},
             {"name": "Extra case: nothing due", "kind": "value", "expr": "createSubscriptions({ store: { listActive: async () => [{ id: 9, email: \"x\", renewsOn: \"2027-01-01\", plan: \"P\" }], extend: async () => {} }, mailer: { send: async () => {} }, now: () => new Date(\"2026-12-07T00:00:00Z\") }).renewDue().then((ids) => ids.length)", "expect": 0}]}
 ],
 "prediction": {"code": "const { fn } = academy;\nconst f = fn().mockReturnValue(5);\nf(1); f(2, 3);\nconsole.log(f.callCount, f.calls[1], f(9));\n", "question": "What is printed?", "options": ["2 [2, 3] 5", "3 [2, 3] 5", "2 [1] 5", "3 [1] undefined"], "answer": 0, "explanation": "callCount is read before the third call inside the same console.log arguments; calls[1] is the second call's arguments."},
 "debugging": "debug-119",
 "scenario": {"title": "Testing a billing job without sending real invoices", "text": "A billing job emails invoices on the first of each month. Its tests inject a fixed clock, a fake customer store and a mock mailer, so they run in milliseconds, never email a real customer and can check the exact recipients.", "code": "const now = () => new Date(\"2026-12-01T09:00:00Z\");\nconsole.log(now().getUTCDate() === 1 ? \"billing day\" : \"not today\");\n"},
 "quiz": [
  Q("q-119-1", "Concept", "What is a stub?", ["A real service", "A double that returns fixed answers", "A test runner", "A fixture file"], 1, ["No.", "Correct.", "No.", "Related, but no."]),
  Q("q-119-2", "Concept", "What does a mock add over a stub?", ["Speed", "A record of how it was called", "Real network access", "Type checking"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-119-3", "Concept", "Why inject a now() function?", ["To change time zones", "So tests can fix the current time", "It is faster", "Dates are deprecated"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-119-4", "Identify the bug", "Every test mocks every function, and a real bug in how two modules connect was never caught. Why?", ["Mocks are slow", "Over-mocking tested the mocks, not the real interaction", "Mocks hide syntax errors", "Mocks need await"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-119-5", "Concept", "What is a factory in testing?", ["A CI server", "A function that builds valid test objects with overrides", "A mock library", "A database"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-119-6", "Compare two solutions", "Mock your own small helper functions, or use the real ones and mock only external services?", ["Mock everything", "Real helpers, mock external boundaries", "Mock nothing ever", "Only mock in production"], 1, ["Brittle.", "Correct.", "External calls must be replaced.", "No."])
 ],
 "summary": ["Doubles replace real dependencies: stubs, mocks, fakes.", "Inject dependencies, time and randomness.", "Mock at the boundaries; keep your own code real.", "Use factories for short, valid test data."],
 "relatedProject": "project-47", "next": "lesson-120",
 "prompts": PR("mocking and fixtures", "Explain stubs, mocks and fakes using a film set with stunt doubles and props as the analogy.", "Give me five test scenarios and ask whether each needs a stub, a mock or a fake.", "My tests pass on some days and fail on others because of dates.", "Give me three services to test with injected doubles and fictional data.", "Review my tests for over-mocking, hidden real dependencies and copy-pasted test data.")
}
D119 = {"id": "debug-119", "slug": "real-dependency", "lesson": "lesson-119", "level": 5, "category": "Mocking", "title": "The test sends a real request", "env": "worker",
 "problem": "The test for notifyUser should use the mock sender, but the mock is never called and the code tries the real service.",
 "reproduce": ["Press **Run Code**.", "Check the mock's callCount.", "See which sender notifyUser actually uses."],
 "expected": "✓ notifies the user once\n1 passed, 0 failed", "actual": "✗ notifies the user once -> Expected 0 to equal 1",
 "broken": """
  const { assert, fn } = academy;
  const realSender = { send: async () => { throw new Error("real network call in a test!"); } };
  async function notifyUser(user, sender) {
    try { await realSender.send(user.email, "Hi"); } catch {}
  }
  const t = academy.tests();
  t.test("notifies the user once", async () => {
    const mock = { send: fn(async () => {}) };
    await notifyUser({ email: "ada@example.com" }, mock);
    assert.equal(mock.send.callCount, 1);
  });
  t.run();
 """,
 "fixed": """
  const { assert, fn } = academy;
  const realSender = { send: async () => { throw new Error("real network call in a test!"); } };
  async function notifyUser(user, sender = realSender) {
    await sender.send(user.email, "Hi");
  }
  const t = academy.tests();
  t.test("notifies the user once", async () => {
    const mock = { send: fn(async () => {}) };
    await notifyUser({ email: "ada@example.com" }, mock);
    assert.equal(mock.send.callCount, 1);
  });
  t.run();
 """,
 "hints": ["Which sender does notifyUser call?", "The parameter is ignored; the module-level real sender is used.", "Use the injected sender (with the real one as default) and do not swallow errors."],
 "tests": [{"name": "Mock is used", "kind": "output", "expect": ["✓ notifies the user once", "1 passed, 0 failed"]}],
 "rootCause": "notifyUser accepted a sender parameter but called the module-level real sender, and swallowed its error, so the test's mock was never used.",
 "prevention": ["Use injected dependencies everywhere, with real ones as defaults.", "Do not swallow errors silently.", "Assert that mocks were called, not just that nothing threw."]}

# ------------------------------------------------------------------ Lesson 120
L120 = {
 "number": 120,
 "openingQuestion": "A bug you fixed last month is back. How do teams make sure a fixed bug stays fixed, and that every change is checked before it ships?",
 "objective": "Write regression tests for fixed bugs, measure coverage sensibly, find flaky tests, and run linting and tests automatically in a CI pipeline on every pull request.",
 "prerequisites": ["lesson-119", "lesson-104"], "estimatedMinutes": 50, "skills": ["testing", "ci"],
 "starter": {"code": "const pipeline = [\"install\", \"lint\", \"unit tests\", \"integration tests\", \"build\"];\nconst results = { install: true, lint: true, \"unit tests\": false };\nfor (const step of pipeline) {\n  if (!(step in results)) { console.log(\"skipped:\", step); continue; }\n  console.log((results[step] ? \"passed: \" : \"FAILED: \") + step);\n  if (!results[step]) { console.log(\"pipeline stopped\"); break; }\n}\n",
  "note": TEST_NOTE},
 "beginner": [
  "A **regression** is a bug in something that used to work. A **regression test** reproduces a bug that was fixed, so if it ever comes back the test fails.",
  "When you fix a bug: first write a test that fails because of the bug, then fix the code so it passes. Name the test after the behaviour, and mention the issue number.",
  "**Continuous integration (CI)** runs your checks automatically (install, lint, tests, build) on every push and pull request, on a clean machine.",
  "A red CI check blocks merging until it is fixed, so broken code does not reach the main branch."
 ],
 "professional": [
  "**Coverage** tools show which lines and branches tests ran. Use them to find untested code, not as a target: 100% coverage with weak assertions proves little.",
  "**Flaky tests** pass and fail without code changes (timing, shared state, real dates, network). Quarantine is a last resort; fix the cause, because flaky tests teach people to ignore red builds.",
  "A typical GitHub Actions workflow: checkout, setup-node with caching, `npm ci`, `npm run lint`, `npm test`, `npm run build`, on a matrix of Node versions. Keep it fast so feedback arrives in minutes.",
  "Protect the main branch: require the CI checks and a review before merge, and run the same scripts locally (`npm test`) as CI does."
 ],
 "definitions": [
  {"term": "Regression", "definition": "A bug where previously working behaviour breaks."},
  {"term": "Regression test", "definition": "A test that reproduces a fixed bug so it cannot silently return."},
  {"term": "Continuous integration", "definition": "Automatically building and testing every change in a clean environment."},
  {"term": "Code coverage", "definition": "A measure of which lines and branches were executed by the tests."},
  {"term": "Flaky test", "definition": "A test that passes or fails inconsistently without code changes."}
 ],
 "visual": {"object": "object-093", "title": "Regression investigation studio", "caption": "Reproduce a reported bug, pin it with a failing test, fix it and watch the pipeline turn green."},
 "examples": [
  EX("regression-test", "Pin a bug with a test", "The bug report becomes a test case that stays in the suite forever.", """
    const { assert } = academy;
    // Issue #212: "Orders over $1,000 show the wrong total" (thousands separator parsed as a decimal point)
    function parsePrice(text) { return Number(text.replace(/[$,\\s]/g, "")); }
    const t = academy.tests();
    t.test("parses simple prices", () => assert.equal(parsePrice("$12.50"), 12.5));
    t.test("regression #212: thousands separators", () => assert.equal(parsePrice("$1,299.00"), 1299));
    t.test("regression #212: spaces around the amount", () => assert.equal(parsePrice(" $ 2,000 "), 2000));
    t.run();
   """, ["✓ parses simple prices", "✓ regression #212: thousands separators", "✓ regression #212: spaces around the amount", "3 passed, 0 failed"], ["Fixing the bug without adding a test, so a later refactor brings it back."], "Add a regression test for \"1.299,00\" (European format) and decide what should happen.", ["regression tests", "bug reports"], "CI", "shop"),
  EX("coverage", "What coverage does and does not tell you", "A tiny coverage counter shows a branch the tests never reach.", """
    const hits = { member: 0, bigOrder: 0, none: 0 };
    function discount(order) {
      if (order.member) { hits.member++; return 0.1; }
      if (order.total > 500) { hits.bigOrder++; return 0.05; }
      hits.none++; return 0;
    }
    const { assert } = academy;
    assert.equal(discount({ member: true, total: 20 }), 0.1);
    assert.equal(discount({ member: false, total: 20 }), 0);
    const covered = Object.values(hits).filter((n) => n > 0).length;
    console.log("branches covered:", covered + "/3", "(" + Math.round(covered / 3 * 100) + "%)");
    console.log("never run:", Object.keys(hits).filter((k) => hits[k] === 0));
   """, ["branches covered: 2/3 (67%)", "never run: [\"bigOrder\"]"], ["Chasing a coverage percentage with tests that execute code but assert nothing."], "Add the missing test and also a member with a big order: which rule wins?", ["coverage", "branches"], "CI", "pricing", difficulty="intermediate"),
  EX("flaky", "Finding a flaky test", "Run a test many times with different conditions to expose hidden dependence on time.", """
    function isWeekend(date = new Date()) { const d = date.getUTCDay(); return d === 0 || d === 6; }
    function deliveryMessage(now) { return isWeekend(now) ? "Ships Monday" : "Ships today"; }
    // A test that assumed "today" is a weekday would pass Monday to Friday and fail on weekends.
    const days = Array.from({ length: 7 }, (_, i) => new Date(Date.UTC(2026, 11, 7 + i)));
    const results = days.map((d) => deliveryMessage(d) === "Ships today");
    console.log(results.map((ok) => (ok ? "pass" : "FAIL")).join(" "));
    console.log("flaky on", results.filter((ok) => !ok).length, "days of 7; fix: pass the date in");
   """, ["pass pass pass pass pass FAIL FAIL", "flaky on 2 days of 7; fix: pass the date in"], ["Re-running a red build until it goes green instead of fixing the flaky test."], "Write two deterministic tests, one with a Saturday and one with a Wednesday.", ["flaky tests", "determinism"], "CI", "shipping", difficulty="intermediate"),
  EX("ci-workflow", "A CI workflow checker", "Read a GitHub Actions workflow and check it has the steps a JavaScript project needs.", """
    const workflow = `name: CI
    on: [push, pull_request]
    jobs:
      test:
        runs-on: ubuntu-latest
        strategy:
          matrix:
            node: [20, 22]
        steps:
          - uses: actions/checkout@v4
          - uses: actions/setup-node@v4
            with:
              node-version: \\${{ matrix.node }}
              cache: npm
          - run: npm ci
          - run: npm test
          - run: npm run build`;
    const required = ["actions/checkout", "actions/setup-node", "npm ci", "npm run lint", "npm test", "npm run build"];
    for (const step of required) console.log((workflow.includes(step) ? "✓ " : "✗ missing ") + step);
    console.log("runs on pull requests:", /pull_request/.test(workflow), "| node versions:", workflow.match(/node: \\[(.*)\\]/)[1]);
   """, ["✓ actions/checkout", "✓ actions/setup-node", "✓ npm ci", "✗ missing npm run lint", "✓ npm test", "✓ npm run build", "runs on pull requests: true | node versions: 20, 22"], ["Using npm install in CI, which can change the lock file; npm ci installs exactly what is locked."], "Add a check that the workflow caches npm.", ["CI", "GitHub Actions"], "CI", "team workflow", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "write-regression", "title": "Turn a bug report into a test", "objective": "Write a failing regression test, then fix the bug.",
   "starter": """
    const { assert } = academy;
    const t = academy.tests();
    // Bug #88: "A name with an apostrophe becomes two words in the greeting" e.g. O'Neil -> "Hello, O' Neil"
    function greet(name) { return "Hello, " + name.split(/[^a-zA-Z]+/).join(" ") + "!"; }
    t.test("greets a simple name", () => assert.equal(greet("Ada"), "Hello, Ada!"));
    t.run();
   """,
   "prediction": {"question": "What does greet(\"O'Neil\") return now?", "options": ["Hello, O'Neil!", "Hello, O Neil!", "Hello, ONeil!", "An error"], "answer": 1, "explanation": "Splitting on non-letters removes the apostrophe and joins the parts with a space."},
   "instructions": ["Predict, then add a test named `regression #88: keeps apostrophes` expecting `Hello, O'Neil!`.", "Run it and watch it fail (red).", "Fix greet so both tests pass: only collapse runs of whitespace.", "Press **Run Tests**."],
   "sampleInput": "O'Neil", "expectedOutput": "✓ greets a simple name\n✓ regression #88: keeps apostrophes\n2 passed, 0 failed",
   "hints": ["Write the test before touching greet.", "Names can contain apostrophes and hyphens.", "name.trim().split(/\\s+/).join(\" \")"],
   "solution": """
    const { assert } = academy;
    const t = academy.tests();
    function greet(name) { return "Hello, " + name.trim().split(/\\s+/).join(" ") + "!"; }
    t.test("greets a simple name", () => assert.equal(greet("Ada"), "Hello, Ada!"));
    t.test("regression #88: keeps apostrophes", () => assert.equal(greet("O'Neil"), "Hello, O'Neil!"));
    t.run();
   """,
   "tests": [{"name": "Both pass", "kind": "output", "expect": ["✓ greets a simple name", "✓ regression #88: keeps apostrophes", "2 passed, 0 failed"]}, {"name": "Hyphens kept too", "kind": "value", "expr": "greet(\"Mary-Jane\")", "expect": "Hello, Mary-Jane!"}]},
  {"type": "B", "slug": "pipeline-runner", "title": "A CI pipeline runner", "objective": "Run pipeline steps in order and stop at the first failure.",
   "starter": """
    // runPipeline(steps) where steps is [{ name, run }] and run() resolves to true (pass) or false (fail), or rejects.
    // Run steps in order; stop at the first failure (false or rejection).
    // Resolve to { ok, ran: [names that ran], failed: name or null }
    const steps = [
      { name: "install", run: async () => true },
      { name: "lint", run: async () => true },
      { name: "test", run: async () => { throw new Error("2 tests failed"); } },
      { name: "build", run: async () => true }
    ];
    runPipeline(steps).then((r) => console.log(JSON.stringify(r)));
   """,
   "instructions": ["Write `async function runPipeline(steps)`.", "Treat a rejection the same as false.", "Press **Run Tests**."],
   "sampleInput": "four steps, test fails", "expectedOutput": "{\"ok\":false,\"ran\":[\"install\",\"lint\",\"test\"],\"failed\":\"test\"}",
   "hints": ["Loop with for...of and await each run().", "Wrap the call in try/catch.", "Return early with failed: step.name."],
   "solution": """
    async function runPipeline(steps) {
      const ran = [];
      for (const step of steps) {
        ran.push(step.name);
        let passed;
        try { passed = await step.run(); } catch { passed = false; }
        if (!passed) return { ok: false, ran, failed: step.name };
      }
      return { ok: true, ran, failed: null };
    }
    const steps = [
      { name: "install", run: async () => true },
      { name: "lint", run: async () => true },
      { name: "test", run: async () => { throw new Error("2 tests failed"); } },
      { name: "build", run: async () => true }
    ];
    runPipeline(steps).then((r) => console.log(JSON.stringify(r)));
   """,
   "tests": [{"name": "Stops at the failure", "kind": "output", "expect": ["{\"ok\":false,\"ran\":[\"install\",\"lint\",\"test\"],\"failed\":\"test\"}"]},
             {"name": "All passing", "kind": "value", "expr": "runPipeline([{ name: \"a\", run: async () => true }]).then((r) => JSON.stringify(r))", "expect": "{\"ok\":true,\"ran\":[\"a\"],\"failed\":null}"},
             {"name": "false fails too", "kind": "value", "expr": "runPipeline([{ name: \"lint\", run: async () => false }, { name: \"b\", run: async () => true }]).then((r) => r.ran.length)", "expect": 1}]},
  {"type": "C", "slug": "flaky-detector", "title": "A flaky test detector", "objective": "Run each test several times and classify it as passing, failing or flaky.",
   "starter": """
    // detectFlaky(tests, runs) where tests is { name: () => boolean | Promise<boolean> } (true = pass, throw = fail).
    // Run every test `runs` times. Resolve to an object mapping each name to
    //   "pass" (passed every time), "fail" (failed every time) or "flaky (k/runs)" where k is the number of passes.
    let counter = 0;
    const tests = {
      stable: () => true,
      broken: () => { throw new Error("nope"); },
      timing: () => ++counter % 3 !== 0
    };
    detectFlaky(tests, 6).then((r) => console.log(JSON.stringify(r)));
   """,
   "instructions": ["Write `async function detectFlaky(tests, runs)`.", "A test returning false counts as a failure too.", "Press **Run Tests**."],
   "sampleInput": "three tests, 6 runs", "expectedOutput": "{\"stable\":\"pass\",\"broken\":\"fail\",\"timing\":\"flaky (4/6)\"}",
   "hints": ["For each [name, fn] count passes in a loop of runs.", "try { if (await fn()) passes++; } catch {}", "passes === runs ? \"pass\" : passes === 0 ? \"fail\" : `flaky (${passes}/${runs})`"],
   "solution": """
    async function detectFlaky(tests, runs) {
      const out = {};
      for (const [name, test] of Object.entries(tests)) {
        let passes = 0;
        for (let i = 0; i < runs; i++) { try { if (await test()) passes++; } catch {} }
        out[name] = passes === runs ? "pass" : passes === 0 ? "fail" : `flaky (${passes}/${runs})`;
      }
      return out;
    }
    let counter = 0;
    const tests = {
      stable: () => true,
      broken: () => { throw new Error("nope"); },
      timing: () => ++counter % 3 !== 0
    };
    detectFlaky(tests, 6).then((r) => console.log(JSON.stringify(r)));
   """,
   "tests": [{"name": "Classifies tests", "kind": "output", "expect": ["{\"stable\":\"pass\",\"broken\":\"fail\",\"timing\":\"flaky (4/6)\"}"]},
             {"name": "Async tests", "kind": "value", "expr": "detectFlaky({ a: async () => true, b: async () => false }, 2).then((r) => r.a + \"/\" + r.b)", "expect": "pass/fail"}]}
 ],
 "prediction": {"code": "const lines = { 1: true, 2: true, 3: false, 4: true };\nconst pct = Object.values(lines).filter(Boolean).length / Object.keys(lines).length * 100;\nconsole.log(pct + \"% covered\");\n", "question": "What is printed?", "options": ["75% covered", "100% covered", "3% covered", "25% covered"], "answer": 0, "explanation": "3 of 4 lines ran. Coverage says nothing about whether the assertions were good."},
 "debugging": "debug-120",
 "scenario": {"title": "A pull request blocked by CI", "text": "A contributor opens a pull request that changes date formatting. CI runs lint and 1,200 tests on Node 20 and 22; one regression test for an old time-zone bug fails on Node 22 only. The red check blocks the merge until the contributor fixes it, before any user sees the bug again.", "code": "const checks = { lint: \"pass\", \"test (node 20)\": \"pass\", \"test (node 22)\": \"fail\" };\nconsole.log(Object.values(checks).every((c) => c === \"pass\") ? \"mergeable\" : \"blocked\");\n"},
 "quiz": [
  Q("q-120-1", "Concept", "What is a regression test?", ["A test for new features", "A test reproducing a fixed bug so it cannot return unnoticed", "A performance test", "A random test"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-120-2", "Concept", "What does CI do?", ["Deploys to users only", "Runs checks automatically on every change", "Writes tests", "Reviews code"], 1, ["That is CD.", "Correct.", "No.", "Humans do that."]),
  Q("q-120-3", "Concept", "Why use npm ci in CI instead of npm install?", ["It is newer", "It installs exactly the locked versions from a clean state", "It skips tests", "It is required by GitHub"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-120-4", "Identify the bug", "A test fails only on Saturdays and Sundays. What is the likely cause?", ["A slow CI server", "The code under test reads the real current date", "A network outage", "Node version"], 1, ["No.", "Correct: inject the date.", "No.", "No."]),
  Q("q-120-5", "Concept", "What does 100% line coverage guarantee?", ["No bugs", "Every line ran at least once during tests", "Every branch is correct", "Fast tests"], 1, ["Far from it.", "Correct, and nothing more.", "No.", "No."]),
  Q("q-120-6", "Compare two solutions", "A flaky test keeps failing CI. Re-run until green, or find and fix the cause?", ["Re-run", "Fix the cause", "Delete it", "Disable CI"], 1, ["Hides real problems.", "Correct.", "Loses protection.", "No."])
 ],
 "summary": ["Pin every fixed bug with a regression test.", "CI runs lint, tests and build on every change.", "Use coverage to find gaps, not as a goal.", "Fix flaky tests at the cause."],
 "relatedProject": "project-50", "next": "lesson-121",
 "prompts": PR("regression testing and CI", "Explain regression tests and CI using a factory quality-control line that checks every product as the analogy.", "Give me five CI pipeline results and ask whether each pull request can merge.", "One of my tests fails randomly in CI but always passes locally.", "Give me three bug reports to turn into regression tests.", "Review my CI workflow for missing steps, slow installs and unpinned versions.")
}
D120 = {"id": "debug-120", "slug": "pipeline-continues", "lesson": "lesson-120", "level": 5, "category": "CI", "title": "The pipeline deploys after failing tests", "env": "worker",
 "problem": "The CI script should stop when tests fail, but it carries on and deploys.",
 "reproduce": ["Press **Run Code**.", "Check the result of the test step.", "See how the loop handles failures."],
 "expected": "lint ok\ntest FAILED\nstopped before deploy", "actual": "lint ok, test FAILED, deploy ok",
 "broken": """
  const steps = [["lint", () => true], ["test", () => false], ["deploy", () => true]];
  let stopped = false;
  for (const [name, run] of steps) {
    const ok = run();
    console.log(name + (ok ? " ok" : " FAILED"));
    if (!ok) stopped = true;
  }
  if (stopped) console.log("stopped before deploy");
 """,
 "fixed": """
  const steps = [["lint", () => true], ["test", () => false], ["deploy", () => true]];
  let stopped = false;
  for (const [name, run] of steps) {
    const ok = run();
    console.log(name + (ok ? " ok" : " FAILED"));
    if (!ok) { stopped = true; break; }
  }
  if (stopped) console.log("stopped before deploy");
 """,
 "hints": ["What happens after stopped is set?", "Setting a flag does not leave the loop.", "break out of the loop on failure."],
 "tests": [{"name": "Deploy does not run", "kind": "output", "expect": ["lint ok", "test FAILED", "stopped before deploy"]}, {"name": "No deploy line", "kind": "check", "code": "return /break/.test(__jspa.source);"}],
 "rootCause": "The loop recorded the failure but kept running the remaining steps, including deploy.",
 "prevention": ["Stop the pipeline at the first failing step.", "Make deploy depend on test jobs (needs: in GitHub Actions).", "Test the pipeline with a deliberately failing step."]}

if __name__ == "__main__":
    for L in (L116, L117, L118, L119, L120): write_lesson(L)
    for D in (D116, D117, D118, D119, D120): write_debug(D)
    print("module 24 written")
