"""Module 19 · Modules and Application Architecture (Lessons 91–95)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

MOD_NOTE = ("The code runner is a single file, so these lessons turn module source text into a data: URL and load it with import(). "
            "The random comment gives every run a fresh copy, because browsers cache modules by URL. In a real project each module is its own .js file.")
MOD = 'const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\\n// " + Math.random());'

def m(code):
    """Prefix example code with the mod() helper line."""
    return "\n    " + MOD + code

# ------------------------------------------------------------------ Lesson 91
L91 = {
 "number": 91,
 "openingQuestion": "Your app.js is 2,000 lines long and every function can see every variable. How do professional projects split code into files that only share what they choose to?",
 "objective": "Use ES module syntax: named and default exports, import forms, namespaces, live bindings, module scope and dynamic import().",
 "prerequisites": ["lesson-079", "lesson-075"], "estimatedMinutes": 50, "skills": ["modules", "architecture"],
 "starter": {"code": MOD + "\nconst math = await import(mod(\"export const add = (a, b) => a + b; export default function double(n) { return n * 2; }\"));\nconsole.log(math.add(2, 3), math.default(4));\n",
  "note": MOD_NOTE},
 "beginner": [
  "A **module** is a file with its own scope. Its variables stay private unless the file **exports** them.",
  "`export const tax = 0.13;` and `export function total() {}` are **named exports**. A file may also have one **default export**: `export default class Cart {}`.",
  "Another file **imports** what it needs: `import { tax, total } from \"./pricing.js\";` for named exports, `import Cart from \"./cart.js\";` for the default.",
  "In a web page you load the entry file with `<script type=\"module\" src=\"app.js\"></script>`. Modules run in strict mode and are deferred automatically."
 ],
 "professional": [
  "Imports are **live bindings**, not copies: if the exporting module changes an exported `let`, importers see the new value. Importers cannot assign to them.",
  "A module runs **once**, the first time it is imported; every importer shares the same instance. That makes a module a natural home for shared services.",
  "`import * as pricing from \"./pricing.js\"` gives a frozen **namespace** object. `import(\"./chart.js\")` loads a module on demand and returns a promise, which is how apps split code.",
  "Prefer named exports in shared code: they are easier to search for, rename and tree-shake. Keep side effects (DOM changes, network calls) out of module top level where possible."
 ],
 "definitions": [
  {"term": "ES module", "definition": "A JavaScript file with its own scope that shares values through import and export."},
  {"term": "Named export", "definition": "A value exported under its own name and imported with braces."},
  {"term": "Default export", "definition": "The single main value of a module, imported without braces under any name."},
  {"term": "Live binding", "definition": "An import that always reflects the exporting module's current value."},
  {"term": "Dynamic import", "definition": "import(path), which loads a module at runtime and returns a promise for its namespace."}
 ],
 "visual": {"object": "object-075", "title": "Module dependency graph", "caption": "See which modules import which, and the order in which they are evaluated."},
 "examples": [
  EX("named-default", "Named and default exports", "A module can export several named values and one default.", m("""
    const pricing = await import(mod(`
      export const TAX = 0.13;
      export function withTax(amount) { return Math.round(amount * (1 + TAX) * 100) / 100; }
      export default function formatPrice(n) { return "$" + n.toFixed(2); }
    `));
    const { TAX, withTax, default: formatPrice } = pricing;
    console.log(TAX, withTax(10));
    console.log(formatPrice(withTax(24.99)));
    console.log(Object.keys(pricing));
   """), ["0.13 11.3", "$28.24", "[\"TAX\", \"default\", \"withTax\"]"], ["Importing a default export with braces: import { formatPrice } fails when it is the default."], "Add a named export DISCOUNT and use it.", ["export", "default export", "namespace"], "modules", "shop"),
  EX("live-binding", "Live bindings and read-only imports", "Importers see changes made inside the module, but cannot assign to the import.", m("""
    const counter = await import(mod(`
      export let count = 0;
      export function increment() { count++; }
    `));
    console.log(counter.count);
    counter.increment();
    counter.increment();
    console.log(counter.count);
    try { counter.count = 100; } catch (e) { console.log(e.name + ": imports are read-only"); }
    console.log(counter.count);
   """), ["0", "2", "TypeError: imports are read-only", "2"], ["Expecting an imported let to be a copy that never changes."], "Add a reset() export.", ["live bindings", "read-only"], "modules", "counter widget", difficulty="intermediate"),
  EX("runs-once", "A module is evaluated once", "Every importer shares the same module instance, so module state is shared.", m("""
    const storeUrl = mod(`
      const items = [];
      export const add = (x) => items.push(x);
      export const size = () => items.length;
    `);
    const a = await import(storeUrl);
    const b = await import(storeUrl);
    a.add("lamp");
    b.add("pen");
    console.log(a === b, a.size(), b.size());
    const fresh = await import(mod("export const size = () => 0;"));
    console.log(fresh === a);
   """), ["true 2 2", "false"], ["Expecting each import to get its own copy of module state."], "Import storeUrl a third time and check size().", ["module instance", "singleton"], "modules", "cart store", difficulty="intermediate"),
  EX("dynamic", "Loading modules on demand", "import() returns a promise, so heavy features can load only when needed.", m("""
    const features = {
      chart: mod("export function render(data) { return 'chart with ' + data.length + ' points'; }"),
      table: mod("export function render(data) { return 'table with ' + data.length + ' rows'; }")
    };
    async function show(kind, data) {
      if (!features[kind]) return "unknown view: " + kind;
      const view = await import(features[kind]);
      return view.render(data);
    }
    console.log(await show("chart", [3, 5, 8]));
    console.log(await show("table", [1, 2]));
    console.log(await show("map", []));
   """), ["chart with 3 points", "table with 2 rows", "unknown view: map"], ["Forgetting that import() is asynchronous and using the result without await."], "Add a list view.", ["dynamic import", "code splitting"], "modules", "dashboard", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "default-vs-named", "title": "The formatter is undefined", "objective": "Match the import to the kind of export.",
   "starter": m("""
    const dates = await import(mod(`
      export default function formatDate(d) { return d.toISOString().slice(0, 10); }
      export const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
    `));
    const { formatDate, WEEKDAYS } = dates;
    try {
      const d = new Date(Date.UTC(2026, 11, 2));
      console.log(formatDate(d), WEEKDAYS[d.getUTCDay()]);
    } catch (e) {
      console.log(e.name);
    }
   """),
   "prediction": {"question": "What does the starter print?", "options": ["2026-12-02 Wed", "TypeError", "undefined Wed", "SyntaxError"], "answer": 1, "explanation": "formatDate is the default export, so the namespace has it under default, not formatDate. Calling undefined throws a TypeError."},
   "instructions": ["Predict, then run.", "Read the default export correctly (rename `default` to `formatDate` in the destructuring) so the output is `2026-12-02 Wed`.", "Press **Run Tests**."],
   "sampleInput": "2 December 2026", "expectedOutput": "2026-12-02 Wed",
   "hints": ["Log Object.keys(dates).", "The default export is stored under the name default.", "const { default: formatDate, WEEKDAYS } = dates;"],
   "solution": m("""
    const dates = await import(mod(`
      export default function formatDate(d) { return d.toISOString().slice(0, 10); }
      export const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
    `));
    const { default: formatDate, WEEKDAYS } = dates;
    try {
      const d = new Date(Date.UTC(2026, 11, 2));
      console.log(formatDate(d), WEEKDAYS[d.getUTCDay()]);
    } catch (e) {
      console.log(e.name);
    }
   """),
   "tests": [{"name": "Prints the date", "kind": "output", "expect": ["2026-12-02 Wed"]}]},
  {"type": "B", "slug": "validation-module", "title": "A validation module", "objective": "Write module source with named exports and use it.",
   "starter": m("""
    // Write the source of a module with three named exports:
    //   isEmail(text)    -> true when text has one "@" with characters on both sides and a "." after it
    //   isRequired(text) -> true when text is not empty after trimming
    //   validate(form)   -> an array of messages: "email is invalid", "name is required"
    // Load it with import(mod(source)) into a const called validation, then:
    const source = `
      // TODO
    `;
    const validation = await import(mod(source));
    console.log(validation.validate({ name: "Ada", email: "ada@example.com" }));
    console.log(validation.validate({ name: "  ", email: "ada@example" }));
   """),
   "instructions": ["Fill in the module source with the three named exports.", "`validate` must use the other two functions.", "Press **Run Tests**."],
   "sampleInput": "two forms", "expectedOutput": "[]\n[\"name is required\", \"email is invalid\"]",
   "hints": ["Inside a template literal, avoid backticks in the module code: use quotes.", "export function isEmail(t) { return /^[^@]+@[^@]+\\.[^@]+$/.test(t); }", "validate checks name first, then email, pushing messages into an array."],
   "solution": m("""
    const source = `
      export function isEmail(text) { return /^[^@\\\\s]+@[^@\\\\s]+\\\\.[^@\\\\s]+$/.test(text); }
      export function isRequired(text) { return String(text ?? "").trim() !== ""; }
      export function validate(form) {
        const problems = [];
        if (!isRequired(form.name)) problems.push("name is required");
        if (!isEmail(form.email)) problems.push("email is invalid");
        return problems;
      }
    `;
    const validation = await import(mod(source));
    console.log(validation.validate({ name: "Ada", email: "ada@example.com" }));
    console.log(validation.validate({ name: "  ", email: "ada@example" }));
   """),
   "tests": [{"name": "Prints both results", "kind": "output", "expect": ["[]", "[\"name is required\", \"email is invalid\"]"]}, {"name": "isEmail is exported", "kind": "value", "expr": "[validation.isEmail(\"a@b.co\"), validation.isEmail(\"a@b\")]", "expect": [True, False]}]},
  {"type": "C", "slug": "module-graph", "title": "Two modules that depend on each other in one direction", "objective": "Build a module that imports another.",
   "starter": m("""
    // 1. currencyUrl = mod(source) exporting: RATES = { USD: 1, EUR: 0.9, JPY: 150 } and convert(amount, to)
    //    convert rounds to 2 decimals and throws RangeError("Unknown currency X") for unknown codes.
    // 2. priceUrl = mod(source) that IMPORTS convert from currencyUrl (use the URL inside the source)
    //    and exports default function priceTag(usd, code) -> "29.99 USD = 26.99 EUR"
    // 3. Import priceUrl and print priceTag(29.99, "EUR") and priceTag(10, "JPY").
   """),
   "instructions": ["Create both module URLs; the second module's source must contain `import { convert } from \"<currencyUrl>\"`.", "Print the two price tags.", "Press **Run Tests**."],
   "sampleInput": "29.99 EUR, 10 JPY", "expectedOutput": "29.99 USD = 26.99 EUR\n10 USD = 1500 JPY",
   "hints": ["Use a template literal to put currencyUrl inside the second source: import { convert } from \"${currencyUrl}\";", "Math.round(amount * RATES[to] * 100) / 100", "const { default: priceTag } = await import(priceUrl);"],
   "solution": m("""
    const currencyUrl = mod(`
      export const RATES = { USD: 1, EUR: 0.9, JPY: 150 };
      export function convert(amount, to) {
        if (!(to in RATES)) throw new RangeError("Unknown currency " + to);
        return Math.round(amount * RATES[to] * 100) / 100;
      }
    `);
    const priceUrl = mod(`
      import { convert } from "${currencyUrl}";
      export default function priceTag(usd, code) { return usd + " USD = " + convert(usd, code) + " " + code; }
    `);
    const { default: priceTag } = await import(priceUrl);
    console.log(priceTag(29.99, "EUR"));
    console.log(priceTag(10, "JPY"));
   """),
   "tests": [{"name": "Prints both tags", "kind": "output", "expect": ["29.99 USD = 26.99 EUR", "10 USD = 1500 JPY"]}, {"name": "Unknown currency", "kind": "value", "expr": "import(priceUrl).then((m) => { try { m.default(1, \"XYZ\"); } catch (e) { return e.message; } })", "expect": "Unknown currency XYZ"}, {"name": "The price module imports the currency module", "kind": "check", "code": "return /import\\s*\\{\\s*convert\\s*\\}\\s*from/.test(__jspa.source)", "expectText": "import { convert } from … is used"}]}
 ],
 "prediction": {"code": "// counter.js\nexport let n = 0;\nexport const inc = () => n++;\n\n// app.js\nimport { n, inc } from \"./counter.js\";\ninc();\nconsole.log(n);\n", "question": "What does app.js print?", "options": ["0", "1", "undefined", "It throws"], "answer": 1, "explanation": "Imports are live bindings to the exporting module's variable, so app.js sees the updated value."},
 "debugging": "debug-091",
 "scenario": {"title": "Splitting a growing app", "text": "A team's single 3,000-line script kept breaking because unrelated features shared global variables. Moving each feature into a module with explicit exports meant a file could only use what it imported, and a missing import became an immediate, clear error instead of a silent collision.", "code": "// cart.js would contain: export function addItem(cart, item) { ... }\n// app.js would contain: import { addItem } from \"./cart.js\";\nfunction addItem(cart, item) { return [...cart, item]; }\nconsole.log(addItem([\"lamp\"], \"pen\"));\n"},
 "quiz": [
  Q("q-091-1", "Concept", "How many default exports can a module have?", ["None", "One", "Two", "Unlimited"], 1, ["It may have one.", "Correct.", "Only one.", "Only one."]),
  Q("q-091-2", "Identify the bug", "Why is formatPrice undefined?", ["The file is missing", "formatPrice is the default export but is imported with braces", "Modules are strict", "Wrong extension"], 1, ["It loads.", "Correct.", "Unrelated.", "Unrelated."], "// price.js\nexport default function formatPrice() {}\n// app.js\nimport { formatPrice } from \"./price.js\";"),
  Q("q-091-3", "Concept", "What does import() return?", ["The module", "A promise for the module namespace", "A URL", "Nothing"], 1, ["It is asynchronous.", "Correct.", "No.", "It returns a promise."]),
  Q("q-091-4", "Predict the output", "Both files import store.js and add an item. What does size() return?", ["1", "2", "0", "It throws"], 1, ["They share one instance.", "Correct: the module runs once.", "Items were added.", "It is valid."]),
  Q("q-091-5", "Concept", "Which attribute loads a module in HTML?", ["defer", "type=\"module\"", "async", "src only"], 1, ["Not enough.", "Correct.", "Not enough.", "Not enough."]),
  Q("q-091-6", "Compare two solutions", "Which is easier to rename and search for across a project?", ["Default exports everywhere", "Named exports", "Global variables", "They are equal"], 1, ["Each importer picks its own name.", "Correct.", "Worst.", "Named exports keep one name."])
 ],
 "summary": ["Modules have their own scope and share through export and import.", "Named exports use braces; the default export does not.", "Imports are live, read-only bindings; a module runs once.", "import() loads code on demand."],
 "relatedProject": "project-39", "next": "lesson-092",
 "prompts": PR("ES modules", "Explain ES modules using the departments of a company as the analogy.", "Give me five import and export pairs to check for mistakes.", "My import is undefined but the file exports the function.", "Create three exercises on named exports, default exports and dynamic import.", "Review my module structure for unclear exports and top-level side effects.")
}
D91 = {"id": "debug-091", "slug": "import-copy-not-live", "lesson": "lesson-091", "level": 4, "category": "Modules", "title": "The theme never changes", "env": "worker",
 "problem": "A theme module exports the current theme and a toggle function. After toggling, the app still reports the old theme.",
 "reproduce": ["Press **Run Code**.", "Compare the value read before and after toggling.", "Check where the theme value is read."],
 "expected": "before: light\nafter: dark", "actual": "before: light\nafter: light",
 "broken": "\n  " + MOD + """
  const theme = await import(mod(`
    export let current = "light";
    export function toggle() { current = current === "light" ? "dark" : "light"; }
  `));
  const savedTheme = theme.current;
  console.log("before: " + savedTheme);
  theme.toggle();
  console.log("after: " + savedTheme);
 """,
 "fixed": "\n  " + MOD + """
  const theme = await import(mod(`
    export let current = "light";
    export function toggle() { current = current === "light" ? "dark" : "light"; }
  `));
  console.log("before: " + theme.current);
  theme.toggle();
  console.log("after: " + theme.current);
 """,
 "hints": ["Is savedTheme connected to the module?", "Copying an import into a local variable takes a snapshot.", "Read theme.current each time you need the current value."],
 "tests": [{"name": "Shows the new theme", "kind": "output", "expect": ["before: light", "after: dark"]}],
 "rootCause": "The value was copied into a local constant. The module's live binding changed, but the copy kept the old string.",
 "prevention": ["Read imported values at the point of use, or expose a getter function.", "Do not cache module state in local variables.", "Prefer functions like getTheme() for values that change."]}

# ------------------------------------------------------------------ Lesson 92
L92 = {
 "number": 92,
 "openingQuestion": "You have split your app into modules, but now there are thirty files. How do you decide what goes where, so that next month you can still find things?",
 "objective": "Organize a multi-file application into layers (data, logic, state, UI, services), give each module one responsibility, and keep dependencies pointing one way.",
 "prerequisites": ["lesson-091", "lesson-075"], "estimatedMinutes": 50, "skills": ["architecture", "modules"],
 "starter": {"code": "// A typical layout for a small app:\nconst layout = {\n  \"src/main.js\": \"starts the app, wires everything together\",\n  \"src/api/products.js\": \"talks to the server\",\n  \"src/logic/cart.js\": \"pure rules: totals, discounts\",\n  \"src/state/store.js\": \"holds and updates app state\",\n  \"src/ui/render-cart.js\": \"turns state into HTML\"\n};\nfor (const [file, job] of Object.entries(layout)) console.log(file.padEnd(22) + job);\n",
  "note": "Each file has one job, described in a few words."},
 "beginner": [
  "Group files by **responsibility**. Common layers are: **api/services** (talking to servers), **logic** (rules and calculations), **state** (the app's data), **ui** (DOM and rendering) and one **entry** file (`main.js`) that wires them together.",
  "A module should have **one job** you can describe in a sentence. If the description needs \"and\" several times, split it.",
  "Logic modules should not touch the DOM or the network. Pure functions are easy to test and reuse.",
  "Name files after what they contain (`cart-totals.js`, `format-date.js`) rather than `utils.js` or `helpers2.js`."
 ],
 "professional": [
  "Keep dependencies pointing **inward**: UI may import logic, logic never imports UI. Then logic can be tested without a browser and the UI can change freely.",
  "**Circular imports** (a imports b, b imports a) are a design smell. They can give `undefined` or \"cannot access before initialization\" errors at startup; extract the shared part into a third module.",
  "A feature folder (`features/cart/{api,logic,ui}.js`) scales better than one giant folder per layer once an app has many features.",
  "An `index.js` that re-exports a folder's public pieces (a \"barrel\") gives a clean import path, but do not let it hide a tangle of dependencies."
 ],
 "definitions": [
  {"term": "Layer", "definition": "A group of modules with the same kind of responsibility, such as UI or data access."},
  {"term": "Single responsibility", "definition": "The idea that a module should have one reason to change."},
  {"term": "Entry point", "definition": "The module that starts the application and connects the other parts."},
  {"term": "Circular dependency", "definition": "Two or more modules that import each other, directly or indirectly."},
  {"term": "Barrel file", "definition": "An index module that re-exports the public parts of a folder."}
 ],
 "visual": {"object": "object-075", "title": "Module dependency graph", "caption": "Draw the imports between modules and spot arrows that point the wrong way or form a cycle."},
 "examples": [
  EX("layers", "One feature in layers", "Each part does one job; main wires them together.", """
    // logic/cart.js: pure rules
    const cartLogic = {
      total: (items) => items.reduce((s, i) => s + i.price * i.qty, 0),
      withDiscount: (total, code) => code === "SAVE10" ? total * 0.9 : total
    };
    // state/store.js: holds data, notifies listeners
    function createStore(initial) {
      let state = initial;
      const listeners = [];
      return {
        get: () => state,
        update(fn) { state = fn(state); listeners.forEach((l) => l(state)); },
        subscribe: (l) => listeners.push(l)
      };
    }
    // ui/render.js: turns state into text (HTML in a real app)
    const render = (state) => "Items: " + state.items.length + " | Total: $" + cartLogic.withDiscount(cartLogic.total(state.items), state.code).toFixed(2);
    // main.js: wiring
    const store = createStore({ items: [], code: "" });
    store.subscribe((s) => console.log(render(s)));
    store.update((s) => ({ ...s, items: [...s.items, { price: 24.99, qty: 1 }] }));
    store.update((s) => ({ ...s, items: [...s.items, { price: 4.5, qty: 2 }] }));
    store.update((s) => ({ ...s, code: "SAVE10" }));
   """, ["Items: 1 | Total: $24.99", "Items: 2 | Total: $33.99", "Items: 2 | Total: $30.59"], ["Putting discount rules inside the render function, where they cannot be tested on their own."], "Add a removeItem update.", ["layers", "separation of concerns"], "architecture", "shopping cart"),
  EX("dependency-direction", "Checking dependency direction", "A small script can enforce that inner layers never import outer ones.", """
    const rank = { logic: 0, state: 1, api: 1, ui: 2, main: 3 };
    const imports = {
      "ui/cart-view.js": ["logic/cart.js", "state/store.js"],
      "state/store.js": ["logic/cart.js"],
      "logic/cart.js": ["ui/format.js"],
      "main.js": ["ui/cart-view.js", "api/products.js"]
    };
    const layerOf = (file) => file.includes("/") ? file.split("/")[0] : file.replace(".js", "");
    for (const [file, deps] of Object.entries(imports)) {
      for (const dep of deps) {
        if (rank[layerOf(dep)] > rank[layerOf(file)]) console.log("wrong direction: " + file + " -> " + dep);
      }
    }
    console.log("checked " + Object.keys(imports).length + " files");
   """, ["wrong direction: logic/cart.js -> ui/format.js", "checked 4 files"], ["Letting logic import UI helpers for convenience."], "Add api/products.js importing ui/toast.js and check it.", ["dependency rules", "layers"], "architecture", "code review tool", difficulty="intermediate"),
  EX("find-cycle", "Finding a circular dependency", "A depth-first search over the import graph finds cycles.", """
    const graph = {
      "main.js": ["cart.js", "user.js"],
      "cart.js": ["pricing.js"],
      "pricing.js": ["user.js"],
      "user.js": ["cart.js"]
    };
    function findCycle(graph) {
      const visiting = new Set(), done = new Set();
      function visit(node, path) {
        if (visiting.has(node)) return [...path.slice(path.indexOf(node)), node];
        if (done.has(node)) return null;
        visiting.add(node);
        for (const dep of graph[node] || []) {
          const cycle = visit(dep, [...path, node]);
          if (cycle) return cycle;
        }
        visiting.delete(node);
        done.add(node);
        return null;
      }
      for (const node of Object.keys(graph)) { const c = visit(node, []); if (c) return c; }
      return null;
    }
    console.log(findCycle(graph).join(" -> "));
    graph["user.js"] = [];
    console.log(findCycle(graph));
   """, ["cart.js -> pricing.js -> user.js -> cart.js", "null"], ["Ignoring cycles until a value is undefined at startup."], "Add a second cycle and see which one is found first.", ["circular dependencies", "graphs"], "architecture", "build tool", difficulty="advanced"),
  EX("feature-folders", "Layers or feature folders", "The same files grouped two ways; feature folders keep related code together.", """
    const files = ["api/cart.js", "api/user.js", "logic/cart.js", "logic/user.js", "ui/cart.js", "ui/user.js"];
    const byFeature = {};
    for (const f of files) {
      const [layer, name] = f.split("/");
      const feature = name.replace(".js", "");
      (byFeature[feature] ??= []).push("features/" + feature + "/" + layer + ".js");
    }
    for (const [feature, list] of Object.entries(byFeature)) console.log(feature + ": " + list.join(", "));
   """, ["cart: features/cart/api.js, features/cart/logic.js, features/cart/ui.js", "user: features/user/api.js, features/user/logic.js, features/user/ui.js"], ["Spreading one feature across many distant folders in a large app."], "Add a shared/ folder for code used by both features.", ["feature folders", "project structure"], "architecture", "project setup", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "logic-touches-ui", "title": "The total function prints instead of returning", "objective": "Keep logic free of output so it can be reused.",
   "starter": """
    // logic: should only calculate
    function cartTotal(items) {
      const total = items.reduce((s, i) => s + i.price * i.qty, 0);
      console.log("Total: $" + total.toFixed(2));
    }
    // ui: should format and show
    function showTotal(items) {
      const total = cartTotal(items);
      console.log("Your cart: $" + Number(total).toFixed(2));
    }
    showTotal([{ price: 3.25, qty: 2 }, { price: 15, qty: 1 }]);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Your cart: $21.50", "Total: $21.50 then Your cart: $NaN", "Total: $21.50", "Nothing"], "answer": 1, "explanation": "cartTotal prints instead of returning, so it returns undefined and the UI shows NaN."},
   "instructions": ["Predict, then run.", "Make `cartTotal` a pure logic function that returns the number and prints nothing. Only `showTotal` prints.", "Press **Run Tests**."],
   "sampleInput": "two items", "expectedOutput": "Your cart: $21.50",
   "hints": ["Which function should talk to the user?", "Only the UI function.", "Replace the console.log in cartTotal with return total;"],
   "solution": """
    function cartTotal(items) {
      return items.reduce((s, i) => s + i.price * i.qty, 0);
    }
    function showTotal(items) {
      const total = cartTotal(items);
      console.log("Your cart: $" + Number(total).toFixed(2));
    }
    showTotal([{ price: 3.25, qty: 2 }, { price: 15, qty: 1 }]);
   """,
   "tests": [{"name": "Prints only the UI line", "kind": "output", "expect": ["Your cart: $21.50"]}, {"name": "cartTotal returns a number", "kind": "value", "expr": "cartTotal([{ price: 2, qty: 3 }])", "expect": 6}]},
  {"type": "B", "slug": "classify-files", "title": "Which layer is it?", "objective": "Classify code by responsibility.",
   "starter": """
    // layerFor(description) returns "api", "logic", "state" or "ui" using keywords:
    //   api:   fetch, request, server, endpoint
    //   ui:    DOM, render, click, element, HTML
    //   state: store, subscribe, current state
    //   logic: anything else
    // Check keywords case-insensitively in the order api, ui, state.
    const jobs = ["Fetch products from the server", "Render the cart as HTML", "Calculate tax and discounts", "Store the current state and notify subscribers"];
    for (const j of jobs) console.log(layerFor(j) + ": " + j);
   """,
   "instructions": ["Write `layerFor(description)`.", "Use a table of layers and keywords rather than a long if chain.", "Press **Run Tests**."],
   "sampleInput": "four jobs", "expectedOutput": "api: Fetch products from the server\nui: Render the cart as HTML\nlogic: Calculate tax and discounts\nstate: Store the current state and notify subscribers",
   "hints": ["const rules = [[\"api\", [\"fetch\", ...]], [\"ui\", [...]], [\"state\", [...]]];", "const text = description.toLowerCase();", "Return the first layer whose keywords include one found in text; otherwise \"logic\"."],
   "solution": """
    const rules = [
      ["api", ["fetch", "request", "server", "endpoint"]],
      ["ui", ["dom", "render", "click", "element", "html"]],
      ["state", ["store", "subscribe", "current state"]]
    ];
    function layerFor(description) {
      const text = description.toLowerCase();
      const match = rules.find(([, words]) => words.some((w) => text.includes(w)));
      return match ? match[0] : "logic";
    }
    const jobs = ["Fetch products from the server", "Render the cart as HTML", "Calculate tax and discounts", "Store the current state and notify subscribers"];
    for (const j of jobs) console.log(layerFor(j) + ": " + j);
   """,
   "tests": [{"name": "Prints four layers", "kind": "output", "expect": ["api: Fetch products from the server", "ui: Render the cart as HTML", "logic: Calculate tax and discounts", "state: Store the current state and notify subscribers"]}, {"name": "Click handler", "kind": "value", "expr": "layerFor(\"Handle a CLICK on the button\")", "expect": "ui"}]},
  {"type": "C", "slug": "load-order", "title": "A module load order", "objective": "Order modules so every dependency loads first.",
   "starter": """
    // loadOrder(graph) returns the files in an order where every file comes after the files it imports
    // (a topological sort). Visit files in the order of Object.keys and their imports in listed order.
    // If there is a cycle, throw Error("Circular import: a.js -> b.js -> a.js").
    const graph = {
      "main.js": ["ui.js", "api.js"],
      "ui.js": ["logic.js", "format.js"],
      "api.js": ["format.js"],
      "logic.js": [],
      "format.js": []
    };
    console.log(loadOrder(graph).join(", "));
   """,
   "instructions": ["Write `loadOrder(graph)` with a depth-first search.", "Add a file to the result after all its imports have been added.", "Detect cycles with a set of files currently being visited. Press **Run Tests**."],
   "sampleInput": "five modules", "expectedOutput": "logic.js, format.js, ui.js, api.js, main.js",
   "hints": ["Keep done (Set) and visiting (Set) plus a result array.", "visit(file, path): if visiting has file, throw with [...path, file].", "After visiting all imports, push file and mark it done."],
   "solution": """
    function loadOrder(graph) {
      const done = new Set(), visiting = new Set(), order = [];
      function visit(file, path) {
        if (done.has(file)) return;
        if (visiting.has(file)) {
          const cycle = [...path.slice(path.indexOf(file)), file];
          throw new Error("Circular import: " + cycle.join(" -> "));
        }
        visiting.add(file);
        for (const dep of graph[file] || []) visit(dep, [...path, file]);
        visiting.delete(file);
        done.add(file);
        order.push(file);
      }
      for (const file of Object.keys(graph)) visit(file, []);
      return order;
    }
    const graph = {
      "main.js": ["ui.js", "api.js"],
      "ui.js": ["logic.js", "format.js"],
      "api.js": ["format.js"],
      "logic.js": [],
      "format.js": []
    };
    console.log(loadOrder(graph).join(", "));
   """,
   "tests": [{"name": "Prints the load order", "kind": "output", "expect": ["logic.js, format.js, ui.js, api.js, main.js"]}, {"name": "Detects a cycle", "kind": "value", "expr": "(() => { try { loadOrder({ \"a.js\": [\"b.js\"], \"b.js\": [\"a.js\"] }); } catch (e) { return e.message; } })()", "expect": "Circular import: a.js -> b.js -> a.js"}]}
 ],
 "prediction": {"code": "// Which import breaks the layer rule \"logic never imports ui\"?\nconst imports = { \"ui/list.js\": [\"logic/sort.js\"], \"logic/sort.js\": [\"ui/icons.js\"] };\nconsole.log(Object.keys(imports)[1] + \" -> \" + imports[\"logic/sort.js\"][0]);\n", "question": "Which dependency points the wrong way?", "options": ["ui/list.js -> logic/sort.js", "logic/sort.js -> ui/icons.js", "Both", "Neither"], "answer": 1, "explanation": "UI may use logic, but logic importing UI ties the rules to the interface."},
 "debugging": "debug-092",
 "scenario": {"title": "Onboarding a new developer", "text": "A new developer needs to change how discounts work. In a well-organized project they open logic/discounts.js, read three small pure functions and their tests, and make the change without touching rendering or network code. In the old single-file version, the same rule appeared in four places.", "code": "// logic/discounts.js (exported from that module in a real project)\nconst applyDiscount = (total, pct) => Math.round(total * (100 - pct)) / 100;\nconsole.log(applyDiscount(80, 25));\n"},
 "quiz": [
  Q("q-092-1", "Concept", "Which layer should contain tax calculations?", ["ui", "api", "logic", "main"], 2, ["Rendering only.", "Server calls only.", "Correct.", "Wiring only."]),
  Q("q-092-2", "Concept", "Which direction should dependencies point?", ["Logic imports UI", "UI imports logic", "Everything imports everything", "No imports"], 1, ["Backwards.", "Correct.", "Tangled.", "Unrealistic."]),
  Q("q-092-3", "Identify the bug", "Why is a value undefined at startup?", ["Missing semicolon", "Two modules import each other in a cycle", "Wrong file name", "Strict mode"], 1, ["No.", "Correct: break the cycle with a third module.", "That would fail to load.", "Unrelated."], "// a.js\nimport { b } from \"./b.js\"; export const a = b + 1;\n// b.js\nimport { a } from \"./a.js\"; export const b = a + 1;"),
  Q("q-092-4", "Concept", "What does main.js usually do?", ["All the logic", "Starts the app and wires modules together", "Only CSS", "Nothing"], 1, ["It should stay small.", "Correct.", "No.", "It is the entry point."]),
  Q("q-092-5", "Concept", "A file named utils.js keeps growing. Better?", ["Keep adding", "Split it into files named after what they do", "Rename it utils2.js", "Delete it"], 1, ["It becomes a junk drawer.", "Correct.", "Same problem.", "Code is needed."]),
  Q("q-092-6", "Compare two solutions", "A large app with many features. Which structure keeps related code together?", ["One folder per layer only", "Feature folders with layers inside", "Everything in src/", "Random"], 1, ["Spreads features out.", "Correct.", "Unorganized.", "No."])
 ],
 "summary": ["Give each module one responsibility.", "Organize by layers or features with a small entry point.", "Keep dependencies pointing from UI toward logic.", "Avoid circular imports by extracting shared code."],
 "relatedProject": "project-40", "next": "lesson-093",
 "prompts": PR("organizing multi-file applications", "Explain app layers using a restaurant (waiters, kitchen, pantry) as the analogy.", "Give me five module descriptions and ask which layer each belongs to.", "My modules import each other and something is undefined at startup.", "Create three exercises on layering and dependency direction.", "Review my project's folder structure and imports.")
}
D92 = {"id": "debug-092", "slug": "logic-reads-dom", "lesson": "lesson-092", "level": 4, "category": "Architecture", "title": "The discount rule cannot be reused", "env": "worker",
 "problem": "A discount function works on the page but fails in the reporting script, which has no page. It should be a reusable logic function.",
 "reproduce": ["Press **Run Code**.", "Read the error.", "Find where the function gets its input from."],
 "expected": "report: 90, 45", "actual": "ReferenceError: document is not defined",
 "broken": """
  function discountedTotal(total) {
    const code = document.querySelector("#code").value;
    return code === "SAVE10" ? total * 0.9 : total;
  }
  let line = "report: ";
  try {
    line += [100, 50].map((t) => discountedTotal(t)).join(", ");
  } catch (e) {
    line = e.name + ": " + e.message;
  }
  console.log(line);
 """,
 "fixed": """
  function discountedTotal(total, code) {
    return code === "SAVE10" ? total * 0.9 : total;
  }
  let line = "report: ";
  try {
    line += [100, 50].map((t) => discountedTotal(t, "SAVE10")).join(", ");
  } catch (e) {
    line = e.name + ": " + e.message;
  }
  console.log(line);
 """,
 "hints": ["Where does the code value come from?", "The logic reaches into the DOM, which only exists on the page.", "Pass the code in as a parameter; let the UI layer read the input."],
 "tests": [{"name": "Works without a page", "kind": "output", "expect": ["report: 90, 45"]}, {"name": "No DOM access in logic", "kind": "check", "code": "return !/document\\./.test(__jspa.source)", "expectText": "the logic does not use document"}],
 "rootCause": "The logic function read its input from the DOM, so it depended on the UI layer and could not run anywhere else.",
 "prevention": ["Pass inputs to logic functions as parameters.", "Keep DOM access in UI modules.", "Test logic functions outside the page."]}

# ------------------------------------------------------------------ Lesson 93
L93 = {
 "number": 93,
 "openingQuestion": "Your project uses a date library, a chart library and a test runner, each with its own dependencies. How do you know which versions you are running, and whether an update will break things?",
 "objective": "Read package.json, explain dependencies and devDependencies, interpret semantic versioning ranges, and understand lockfiles, installs and audits.",
 "prerequisites": ["lesson-092"], "estimatedMinutes": 45, "skills": ["dependencies", "tooling"],
 "starter": {"code": "const pkg = JSON.parse(`{\n  \"name\": \"weather-dashboard\",\n  \"version\": \"1.4.0\",\n  \"scripts\": { \"start\": \"vite\", \"test\": \"vitest run\" },\n  \"dependencies\": { \"chart-lib\": \"^3.2.1\", \"date-tools\": \"~2.30.0\" },\n  \"devDependencies\": { \"vitest\": \"^1.6.0\" }\n}`);\nconsole.log(pkg.name + \"@\" + pkg.version);\nconsole.log(\"runtime:\", Object.keys(pkg.dependencies));\nconsole.log(\"development:\", Object.keys(pkg.devDependencies));\n",
  "note": "Package names here are fictional. This lesson reads package data; installing packages happens in a terminal with npm."},
 "beginner": [
  "A **dependency** is code written by someone else that your project uses. **npm** is the standard tool for installing them from the npm registry.",
  "`package.json` describes your project: its name, version, **scripts** (`npm run test`), **dependencies** (needed when the app runs) and **devDependencies** (needed only while developing, like test runners).",
  "`npm install` downloads packages into `node_modules/` and records exact versions in `package-lock.json`. Commit the lockfile; never commit `node_modules`.",
  "Versions follow **semantic versioning**: `MAJOR.MINOR.PATCH`. Patch fixes bugs, minor adds features without breaking anything, major may break your code."
 ],
 "professional": [
  "Ranges: `^3.2.1` accepts any 3.x.x from 3.2.1 up (no new major); `~2.30.0` accepts 2.30.x only; `3.2.1` pins exactly. For 0.x versions, `^0.4.2` only accepts 0.4.x because anything can break before 1.0.",
  "The lockfile makes installs reproducible: everyone, including CI, gets the same tree. Use `npm ci` in automated builds; it installs exactly what the lockfile says.",
  "Each dependency brings its own dependencies (transitive ones). `npm audit` reports known vulnerabilities; `npm outdated` shows what can be updated.",
  "Before adding a package, ask whether a few lines of your own code would do, and check its size, maintenance and licence. Every dependency is code you trust to run."
 ],
 "definitions": [
  {"term": "Dependency", "definition": "An external package your project needs to run or to be developed."},
  {"term": "package.json", "definition": "The file that lists a project's metadata, scripts and dependencies."},
  {"term": "Semantic versioning", "definition": "MAJOR.MINOR.PATCH numbering where each part signals the kind of change."},
  {"term": "Version range", "definition": "A rule such as ^1.2.0 or ~1.2.0 describing which versions are acceptable."},
  {"term": "Lockfile", "definition": "package-lock.json, which records the exact versions installed so installs are reproducible."}
 ],
 "visual": {"object": "object-075", "title": "Module dependency graph", "caption": "Explore a package's dependency tree, including the transitive dependencies it brings along."},
 "examples": [
  EX("semver-parse", "Reading a version", "A version is three numbers that each mean something.", """
    function parse(version) {
      const [major, minor, patch] = version.split(".").map(Number);
      return { major, minor, patch };
    }
    function kindOfChange(from, to) {
      const a = parse(from), b = parse(to);
      if (b.major !== a.major) return "major: may break your code";
      if (b.minor !== a.minor) return "minor: new features, compatible";
      if (b.patch !== a.patch) return "patch: bug fixes";
      return "same version";
    }
    console.log(parse("3.2.1"));
    for (const to of ["3.2.4", "3.5.0", "4.0.0", "3.2.1"]) console.log("3.2.1 -> " + to + ": " + kindOfChange("3.2.1", to));
   """, ["{major: 3, minor: 2, patch: 1}", "3.2.1 -> 3.2.4: patch: bug fixes", "3.2.1 -> 3.5.0: minor: new features, compatible", "3.2.1 -> 4.0.0: major: may break your code", "3.2.1 -> 3.2.1: same version"], ["Comparing versions as strings: \"3.10.0\" < \"3.9.0\" alphabetically."], "Compare 3.9.0 and 3.10.0 as numbers.", ["semver"], "dependencies", "release notes"),
  EX("ranges", "Which versions does a range accept?", "Caret allows minor and patch updates; tilde allows only patches.", """
    const parse = (v) => v.split(".").map(Number);
    const compare = (a, b) => { for (let i = 0; i < 3; i++) if (a[i] !== b[i]) return a[i] - b[i]; return 0; };
    function satisfies(version, range) {
      const v = parse(version);
      if (/^\\d/.test(range)) return compare(v, parse(range)) === 0;
      const base = parse(range.slice(1));
      if (compare(v, base) < 0) return false;
      if (range[0] === "~") return v[0] === base[0] && v[1] === base[1];
      if (range[0] === "^") return base[0] > 0 ? v[0] === base[0] : v[0] === 0 && v[1] === base[1];
      return false;
    }
    const versions = ["3.2.0", "3.2.1", "3.2.9", "3.9.0", "4.0.0"];
    for (const range of ["^3.2.1", "~3.2.1", "3.2.1"]) console.log(range.padEnd(7) + versions.filter((v) => satisfies(v, range)).join(", "));
    console.log("^0.4.2 accepts 0.5.0?", satisfies("0.5.0", "^0.4.2"));
   """, ["^3.2.1 3.2.1, 3.2.9, 3.9.0", "~3.2.1 3.2.1, 3.2.9", "3.2.1  3.2.1", "^0.4.2 accepts 0.5.0? false"], ["Assuming ^ always means any minor update, even for 0.x versions."], "Add a >= range.", ["^ caret", "~ tilde", "ranges"], "dependencies", "package manager", difficulty="intermediate"),
  EX("tree", "Transitive dependencies", "Installing one package can bring many more.", """
    const registry = {
      "chart-lib": ["color-utils", "math-kit"],
      "color-utils": ["math-kit"],
      "math-kit": [],
      "date-tools": ["locale-data"],
      "locale-data": []
    };
    function allDependencies(name, seen = new Set()) {
      for (const dep of registry[name]) {
        if (!seen.has(dep)) { seen.add(dep); allDependencies(dep, seen); }
      }
      return seen;
    }
    for (const top of ["chart-lib", "date-tools"]) console.log(top + " brings: " + [...allDependencies(top)].join(", "));
    const installed = new Set(["chart-lib", "date-tools", ...allDependencies("chart-lib"), ...allDependencies("date-tools")]);
    console.log("packages installed: " + installed.size);
   """, ["chart-lib brings: color-utils, math-kit", "date-tools brings: locale-data", "packages installed: 5"], ["Counting only the packages listed in package.json."], "Add a dependency to math-kit and recount.", ["transitive dependencies"], "dependencies", "package manager", difficulty="intermediate"),
  EX("audit", "An audit report", "Compare installed versions with advisories to find what needs updating.", """
    const lock = { "chart-lib": "3.2.4", "math-kit": "1.0.2", "locale-data": "5.1.0" };
    const advisories = [
      { pkg: "math-kit", below: "1.0.5", severity: "high", title: "Prototype pollution in merge()" },
      { pkg: "locale-data", below: "4.0.0", severity: "low", title: "Slow regular expression" }
    ];
    const lower = (a, b) => { const x = a.split(".").map(Number), y = b.split(".").map(Number); for (let i = 0; i < 3; i++) if (x[i] !== y[i]) return x[i] < y[i]; return false; };
    const found = advisories.filter((a) => lock[a.pkg] && lower(lock[a.pkg], a.below));
    for (const a of found) console.log(a.severity.toUpperCase() + " " + a.pkg + "@" + lock[a.pkg] + ": " + a.title + " (fix: >= " + a.below + ")");
    console.log(found.length + " vulnerable package(s)");
   """, ["HIGH math-kit@1.0.2: Prototype pollution in merge() (fix: >= 1.0.5)", "1 vulnerable package(s)"], ["Ignoring audit warnings for transitive dependencies."], "Add an advisory for chart-lib below 3.3.0.", ["npm audit", "security"], "dependencies", "security review", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "string-version-compare", "title": "The newest version is wrong", "objective": "Compare versions numerically.",
   "starter": """
    const versions = ["1.9.0", "1.10.0", "1.2.5"];
    const newest = [...versions].sort().at(-1);
    console.log("newest: " + newest);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["newest: 1.10.0", "newest: 1.9.0", "newest: 1.2.5", "It throws"], "answer": 1, "explanation": "sort() compares strings character by character, and \"9\" comes after \"1\"."},
   "instructions": ["Predict, then run.", "Sort the versions numerically by major, then minor, then patch, so `1.10.0` is the newest.", "Press **Run Tests**."],
   "sampleInput": "three versions", "expectedOutput": "newest: 1.10.0",
   "hints": ["Split each version into numbers.", "Compare major, then minor, then patch.", "sort((a, b) => { const x = a.split(\".\").map(Number), y = ...; return x[0] - y[0] || x[1] - y[1] || x[2] - y[2]; })"],
   "solution": """
    const versions = ["1.9.0", "1.10.0", "1.2.5"];
    const byVersion = (a, b) => {
      const x = a.split(".").map(Number), y = b.split(".").map(Number);
      return x[0] - y[0] || x[1] - y[1] || x[2] - y[2];
    };
    const newest = [...versions].sort(byVersion).at(-1);
    console.log("newest: " + newest);
   """,
   "tests": [{"name": "Finds 1.10.0", "kind": "output", "expect": ["newest: 1.10.0"]}]},
  {"type": "B", "slug": "caret-check", "title": "Does the update fit the range?", "objective": "Implement caret and tilde ranges.",
   "starter": """
    // satisfies(version, range) for ranges "^x.y.z", "~x.y.z" and exact "x.y.z".
    // ^ : same major, and not lower than the base (for major 0: same minor too)
    // ~ : same major and minor, not lower than the base
    console.log(["2.4.0", "2.9.9", "3.0.0", "2.3.9"].map((v) => satisfies(v, "^2.4.0")));
    console.log(["2.4.7", "2.5.0"].map((v) => satisfies(v, "~2.4.1")));
    console.log(satisfies("0.3.5", "^0.3.1"), satisfies("0.4.0", "^0.3.1"), satisfies("1.0.0", "1.0.0"));
   """,
   "instructions": ["Write `satisfies(version, range)`.", "Compare versions as numbers, never as strings.", "Press **Run Tests**."],
   "sampleInput": "ranges", "expectedOutput": "[true, true, false, false]\n[true, false]\ntrue false true",
   "hints": ["Write compare(a, b) that returns negative, 0 or positive.", "The first character of the range tells you the kind.", "Check the version is not lower than the base before checking major and minor."],
   "solution": """
    const parse = (v) => v.split(".").map(Number);
    const compare = (a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2];
    function satisfies(version, range) {
      const v = parse(version);
      const kind = range[0];
      if (kind !== "^" && kind !== "~") return compare(v, parse(range)) === 0;
      const base = parse(range.slice(1));
      if (compare(v, base) < 0) return false;
      if (kind === "~") return v[0] === base[0] && v[1] === base[1];
      return base[0] > 0 ? v[0] === base[0] : v[0] === 0 && v[1] === base[1];
    }
    console.log(["2.4.0", "2.9.9", "3.0.0", "2.3.9"].map((v) => satisfies(v, "^2.4.0")));
    console.log(["2.4.7", "2.5.0"].map((v) => satisfies(v, "~2.4.1")));
    console.log(satisfies("0.3.5", "^0.3.1"), satisfies("0.4.0", "^0.3.1"), satisfies("1.0.0", "1.0.0"));
   """,
   "tests": [{"name": "Prints the checks", "kind": "output", "expect": ["[true, true, false, false]", "[true, false]", "true false true"]}, {"name": "Numeric comparison", "kind": "value", "expr": "satisfies(\"2.10.0\", \"^2.9.0\")", "expect": True}, {"name": "Tilde lower bound", "kind": "value", "expr": "satisfies(\"2.4.0\", \"~2.4.1\")", "expect": False}]},
  {"type": "C", "slug": "outdated-report", "title": "An npm outdated report", "objective": "Combine ranges, installed versions and the latest versions.",
   "starter": """
    const pkg = { dependencies: { "chart-lib": "^3.2.1", "date-tools": "~2.30.0", "icon-set": "1.4.0" } };
    const installed = { "chart-lib": "3.2.4", "date-tools": "2.30.1", "icon-set": "1.4.0" };
    const available = {
      "chart-lib": ["3.2.4", "3.6.0", "4.1.0"],
      "date-tools": ["2.30.1", "2.30.3", "2.31.0"],
      "icon-set": ["1.4.0", "1.5.0"]
    };
    // For each dependency print: "<name>: current <installed>, wanted <highest matching the range>, latest <highest overall>"
    // Then print "<n> package(s) can be updated without changing package.json" (wanted > current).
   """,
   "instructions": ["Reuse a `satisfies` and a numeric `compare` function.", "`wanted` is the highest available version that satisfies the range; `latest` is the highest available version.", "Press **Run Tests**."],
   "sampleInput": "three packages", "expectedOutput": "chart-lib: current 3.2.4, wanted 3.6.0, latest 4.1.0\ndate-tools: current 2.30.1, wanted 2.30.3, latest 2.31.0\nicon-set: current 1.4.0, wanted 1.4.0, latest 1.5.0\n2 package(s) can be updated without changing package.json",
   "hints": ["Sort each available list with compare, then take the last match.", "wanted = sorted.filter((v) => satisfies(v, range)).at(-1)", "Count packages where compare(wanted, current) > 0."],
   "solution": """
    const pkg = { dependencies: { "chart-lib": "^3.2.1", "date-tools": "~2.30.0", "icon-set": "1.4.0" } };
    const installed = { "chart-lib": "3.2.4", "date-tools": "2.30.1", "icon-set": "1.4.0" };
    const available = {
      "chart-lib": ["3.2.4", "3.6.0", "4.1.0"],
      "date-tools": ["2.30.1", "2.30.3", "2.31.0"],
      "icon-set": ["1.4.0", "1.5.0"]
    };
    const parse = (v) => v.split(".").map(Number);
    const compare = (a, b) => { const x = parse(a), y = parse(b); return x[0] - y[0] || x[1] - y[1] || x[2] - y[2]; };
    function satisfies(version, range) {
      const kind = range[0];
      if (kind !== "^" && kind !== "~") return compare(version, range) === 0;
      const base = range.slice(1), v = parse(version), b = parse(base);
      if (compare(version, base) < 0) return false;
      if (kind === "~") return v[0] === b[0] && v[1] === b[1];
      return b[0] > 0 ? v[0] === b[0] : v[0] === 0 && v[1] === b[1];
    }
    let updatable = 0;
    for (const [name, range] of Object.entries(pkg.dependencies)) {
      const sorted = [...available[name]].sort(compare);
      const wanted = sorted.filter((v) => satisfies(v, range)).at(-1);
      const latest = sorted.at(-1);
      if (compare(wanted, installed[name]) > 0) updatable++;
      console.log(name + ": current " + installed[name] + ", wanted " + wanted + ", latest " + latest);
    }
    console.log(updatable + " package(s) can be updated without changing package.json");
   """,
   "tests": [{"name": "Prints the report", "kind": "output", "expect": ["chart-lib: current 3.2.4, wanted 3.6.0, latest 4.1.0", "date-tools: current 2.30.1, wanted 2.30.3, latest 2.31.0", "icon-set: current 1.4.0, wanted 1.4.0, latest 1.5.0", "2 package(s) can be updated without changing package.json"]}]}
 ],
 "prediction": {"code": "// package.json says \"chart-lib\": \"^3.2.1\"\n// Available: 3.2.1, 3.8.0, 4.0.0\n// Which version does a fresh install (no lockfile) choose?\n", "question": "Which version is installed?", "options": ["3.2.1", "3.8.0", "4.0.0", "None"], "answer": 1, "explanation": "The caret accepts any 3.x version from 3.2.1 up, and npm picks the highest match. 4.0.0 is a new major and is excluded."},
 "debugging": "debug-093",
 "scenario": {"title": "\"It works on my machine\"", "text": "A build broke on the CI server but worked on every laptop. The team had not committed package-lock.json, so CI installed a newer minor version of a dependency that had a bug. Committing the lockfile and using npm ci made every install identical.", "code": "const lock = { \"date-tools\": \"2.30.1\" };\nconsole.log(\"CI installs exactly \" + lock[\"date-tools\"]);\n"},
 "quiz": [
  Q("q-093-1", "Concept", "Where does a test runner belong?", ["dependencies", "devDependencies", "scripts", "node_modules only"], 1, ["It is not needed at runtime.", "Correct.", "Scripts run it but do not list it.", "It must be declared."]),
  Q("q-093-2", "Concept", "What does a MAJOR version change signal?", ["Bug fixes", "New compatible features", "Changes that may break your code", "Nothing"], 2, ["Patch.", "Minor.", "Correct.", "It signals a lot."]),
  Q("q-093-3", "Predict the output", "Does ~1.4.2 accept 1.5.0?", ["Yes", "No", "Only with --force", "Only for 0.x"], 1, ["Tilde fixes the minor.", "Correct.", "No.", "No."]),
  Q("q-093-4", "Identify the bug", "Why do two developers get different versions?", ["npm is broken", "The lockfile is not committed", "The package name is wrong", "Different editors"], 1, ["It is not.", "Correct.", "It installs.", "Unrelated."]),
  Q("q-093-5", "Concept", "Should node_modules be committed?", ["Yes", "No: commit package.json and the lockfile", "Only on Fridays", "Only the biggest packages"], 1, ["It is huge and rebuilt by npm.", "Correct.", "No.", "No."]),
  Q("q-093-6", "Compare two solutions", "You need to pad a string with zeros. Better?", ["Install a padding package", "Use the built-in padStart", "Copy code from a forum", "Write a 50-line function"], 1, ["Unneeded dependency.", "Correct.", "Risky.", "Unneeded."])
 ],
 "summary": ["package.json lists scripts, dependencies and devDependencies.", "Semantic versions are MAJOR.MINOR.PATCH.", "^ allows minor updates, ~ only patches.", "Commit the lockfile, audit regularly and add dependencies with care."],
 "relatedProject": "project-39", "next": "lesson-094",
 "prompts": PR("dependency management with npm", "Explain package.json, semver and lockfiles using a recipe and its ingredients as the analogy.", "Give me five version ranges and versions and ask which match.", "My build works locally but fails on the server after npm install.", "Create three exercises on semver ranges and dependency trees.", "Review my package.json for misplaced dependencies and risky ranges.")
}
D93 = {"id": "debug-093", "slug": "dev-dependency-at-runtime", "lesson": "lesson-093", "level": 4, "category": "Dependencies", "title": "Production is missing a package", "env": "worker",
 "problem": "A deployment script installs only runtime dependencies. The checker should report which packages production will be missing, but it says everything is fine.",
 "reproduce": ["Press **Run Code**.", "Compare the packages the app imports with the ones installed in production.", "Check which lists the checker reads."],
 "expected": "missing in production: date-tools", "actual": "missing in production: none",
 "broken": """
  const pkg = {
    dependencies: { "chart-lib": "^3.2.1" },
    devDependencies: { "date-tools": "~2.30.0", "vitest": "^1.6.0" }
  };
  const importedByApp = ["chart-lib", "date-tools"];
  const productionInstalls = { ...pkg.dependencies, ...pkg.devDependencies };
  const missing = importedByApp.filter((name) => !(name in productionInstalls));
  console.log("missing in production: " + (missing.join(", ") || "none"));
 """,
 "fixed": """
  const pkg = {
    dependencies: { "chart-lib": "^3.2.1" },
    devDependencies: { "date-tools": "~2.30.0", "vitest": "^1.6.0" }
  };
  const importedByApp = ["chart-lib", "date-tools"];
  const productionInstalls = { ...pkg.dependencies };
  const missing = importedByApp.filter((name) => !(name in productionInstalls));
  console.log("missing in production: " + (missing.join(", ") || "none"));
 """,
 "hints": ["Which packages does a production install include?", "Only dependencies, not devDependencies.", "Check against pkg.dependencies alone (and then move date-tools into dependencies)."],
 "tests": [{"name": "Reports the missing package", "kind": "output", "expect": ["missing in production: date-tools"]}],
 "rootCause": "The checker merged devDependencies into the production list, hiding that the app imports date-tools at runtime while it is only a devDependency.",
 "prevention": ["Put every package the running app imports in dependencies.", "Keep devDependencies for build and test tools.", "Test a production install (npm ci --omit=dev) before deploying."]}

# ------------------------------------------------------------------ Lesson 94
L94 = {
 "number": 94,
 "openingQuestion": "Three pages each fetch products, cache them and show errors in their own slightly different way. How do you write that once and reuse it everywhere?",
 "objective": "Apply common design patterns (factory, observer, strategy, adapter, singleton module) and build reusable services with injected dependencies.",
 "prerequisites": ["lesson-089", "lesson-091", "lesson-082"], "estimatedMinutes": 55, "skills": ["design-patterns", "architecture"],
 "starter": {"code": "function createEmitter() {\n  const handlers = {};\n  return {\n    on(event, fn) { (handlers[event] ??= []).push(fn); },\n    emit(event, data) { (handlers[event] || []).forEach((fn) => fn(data)); }\n  };\n}\nconst bus = createEmitter();\nbus.on(\"saved\", (doc) => console.log(\"saved \" + doc.title));\nbus.emit(\"saved\", { title: \"Notes\" });\n",
  "note": "The observer pattern: parts of an app react to events without knowing who sent them."},
 "beginner": [
  "A **design pattern** is a named, proven solution to a common design problem. Knowing the names helps teams talk about code.",
  "**Factory**: a function that creates and returns objects, hiding the details of how they are built.",
  "**Observer** (events, pub/sub): objects subscribe to events and are notified when they happen, so senders and receivers stay independent.",
  "**Strategy**: interchangeable functions for one job (for example, different sort orders or pricing rules) chosen at runtime."
 ],
 "professional": [
  "**Adapter**: wrap an awkward API so the rest of your app sees the shape it expects. When the API changes, only the adapter changes.",
  "**Singleton**: one shared instance. In JavaScript, a module that exports an instance already is one, since modules run once.",
  "A **service** bundles one capability (products, auth, storage) behind a small API. Pass its dependencies in (`createProductService({ fetch, cache })`) so tests can supply fakes; this is **dependency injection**.",
  "Patterns are tools, not goals. Use one when it removes duplication or coupling you actually have; an unnecessary pattern is just extra indirection."
 ],
 "definitions": [
  {"term": "Design pattern", "definition": "A reusable, named solution to a recurring design problem."},
  {"term": "Factory", "definition": "A function or method that creates and returns configured objects."},
  {"term": "Observer", "definition": "A pattern where subscribers are notified when an event occurs."},
  {"term": "Strategy", "definition": "A pattern where interchangeable algorithms are selected at runtime."},
  {"term": "Dependency injection", "definition": "Passing an object's collaborators in from outside instead of creating them inside."}
 ],
 "visual": {"object": "object-072", "title": "Composition laboratory", "caption": "Wire services together and swap a real dependency for a test double."},
 "examples": [
  EX("strategy", "Strategy: swappable pricing rules", "The checkout does not change when a new rule is added.", """
    const pricing = {
      regular: (total) => total,
      member: (total) => total * 0.95,
      sale: (total) => total >= 50 ? total - 10 : total
    };
    function checkout(items, strategy = "regular") {
      const subtotal = items.reduce((s, i) => s + i.price, 0);
      const rule = pricing[strategy];
      if (!rule) throw new Error("Unknown pricing: " + strategy);
      return strategy + ": $" + rule(subtotal).toFixed(2);
    }
    const items = [{ price: 24.99 }, { price: 15 }, { price: 12 }];
    for (const s of ["regular", "member", "sale"]) console.log(checkout(items, s));
   """, ["regular: $51.99", "member: $49.39", "sale: $41.99"], ["A growing if/else chain that must be edited for every new rule."], "Add a student strategy.", ["strategy pattern", "lookup tables"], "patterns", "checkout"),
  EX("observer", "Observer with unsubscribe", "Subscribers can leave; the emitter never needs to know who they are.", """
    function createEmitter() {
      const handlers = new Map();
      return {
        on(event, fn) {
          if (!handlers.has(event)) handlers.set(event, new Set());
          handlers.get(event).add(fn);
          return () => handlers.get(event).delete(fn);
        },
        emit(event, data) { for (const fn of handlers.get(event) ?? []) fn(data); }
      };
    }
    const cart = createEmitter();
    const stopBadge = cart.on("change", (n) => console.log("badge shows " + n));
    cart.on("change", (n) => console.log("saved " + n + " items"));
    cart.emit("change", 2);
    stopBadge();
    cart.emit("change", 3);
   """, ["badge shows 2", "saved 2 items", "saved 3 items"], ["Never removing listeners, so old views keep reacting (a memory leak)."], "Add a once(event, fn) method.", ["observer", "events", "unsubscribe"], "patterns", "shopping cart", difficulty="intermediate"),
  EX("adapter", "Adapter: one shape for two sources", "Each adapter turns a different API response into the same shape.", """
    const fromWeatherApi = (data) => ({ city: data.city, celsius: data.tempC, summary: data.condition });
    const fromLegacy = (data) => ({ city: data.loc.name, celsius: Math.round((data.tempF - 32) * 5 / 9), summary: data.sky });
    const res = await fetch("https://api.example.com/weather?city=Lisbon");
    const modern = fromWeatherApi(await res.json());
    const legacy = fromLegacy({ loc: { name: "Oslo" }, tempF: 27, sky: "Snow" });
    for (const w of [modern, legacy]) console.log(w.city + ": " + w.celsius + "°C, " + w.summary);
   """, ["Lisbon: 19°C, Sunny", "Oslo: -3°C, Snow"], ["Spreading knowledge of an API's field names all over the UI."], "Add an adapter for a third format.", ["adapter pattern", "normalization"], "patterns", "weather dashboard", difficulty="intermediate"),
  EX("service", "A reusable service with injected dependencies", "The service gets fetch and a cache from outside, so a test can count calls.", """
    function createProductService({ fetchFn, cache = new Map() }) {
      return {
        async get(id) {
          if (cache.has(id)) return cache.get(id);
          const res = await fetchFn("https://api.example.com/products/" + id);
          if (!res.ok) throw new Error("Product " + id + ": HTTP " + res.status);
          const product = await res.json();
          cache.set(id, product);
          return product;
        }
      };
    }
    let calls = 0;
    const countingFetch = (url) => { calls++; return fetch(url); };
    const products = createProductService({ fetchFn: countingFetch });
    console.log((await products.get(2)).name, (await products.get(2)).name, "network calls: " + calls);
    try { await products.get(99); } catch (e) { console.log(e.message); }
   """, ["Notebook Notebook network calls: 1", "Product 99: HTTP 404"], ["Creating fetch and the cache inside the service, so tests cannot observe or replace them."], "Add an invalidate(id) method.", ["services", "dependency injection", "caching"], "patterns", "product catalogue", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "hard-coded-dependency", "title": "The test hits the real clock", "objective": "Inject a dependency so the code can be tested.",
   "starter": """
    function createGreeter() {
      return {
        greet(name) {
          const hour = new Date().getHours();
          return (hour < 12 ? "Good morning, " : "Good afternoon, ") + name;
        }
      };
    }
    // This test must pass at any time of day:
    const greeter = createGreeter({ now: () => new Date(2026, 0, 1, 9, 0) });
    console.log(greeter.greet("Ada"));
   """,
   "prediction": {"question": "Is the output always \"Good morning, Ada\"?", "options": ["Yes", "No: it depends on the real time", "It throws", "It prints nothing"], "answer": 1, "explanation": "createGreeter ignores the now option and reads the real clock."},
   "instructions": ["Predict, then run.", "Make `createGreeter({ now })` use the injected `now` function (default: `() => new Date()`) so the output is always `Good morning, Ada`.", "Press **Run Tests**."],
   "sampleInput": "9 AM", "expectedOutput": "Good morning, Ada",
   "hints": ["Accept an options object in createGreeter.", "function createGreeter({ now = () => new Date() } = {})", "Use now().getHours()."],
   "solution": """
    function createGreeter({ now = () => new Date() } = {}) {
      return {
        greet(name) {
          const hour = now().getHours();
          return (hour < 12 ? "Good morning, " : "Good afternoon, ") + name;
        }
      };
    }
    const greeter = createGreeter({ now: () => new Date(2026, 0, 1, 9, 0) });
    console.log(greeter.greet("Ada"));
   """,
   "tests": [{"name": "Morning greeting", "kind": "output", "expect": ["Good morning, Ada"]}, {"name": "Afternoon with an injected clock", "kind": "value", "expr": "createGreeter({ now: () => new Date(2026, 0, 1, 15, 0) }).greet(\"Ben\")", "expect": "Good afternoon, Ben"}]},
  {"type": "B", "slug": "shape-factory", "title": "A shape factory", "objective": "Use a factory with a registry of creators.",
   "starter": """
    // createShape(spec) builds objects from specs like { type: "circle", r: 2 } or { type: "square", side: 3 }
    // Each shape has area() (rounded to 2 decimals) and describe() -> "circle area 12.57"
    // Unknown types throw TypeError("Unknown shape: hexagon").
    // Use a creators object keyed by type, not an if/else chain.
    const specs = [{ type: "circle", r: 2 }, { type: "square", side: 3 }, { type: "rect", w: 2, h: 5 }];
    for (const s of specs) console.log(createShape(s).describe());
   """,
   "instructions": ["Write `creators` and `createShape(spec)`.", "Adding a new shape must only need a new entry in `creators`.", "Press **Run Tests**."],
   "sampleInput": "three specs", "expectedOutput": "circle area 12.57\nsquare area 9\nrect area 10",
   "hints": ["const creators = { circle: (s) => Math.PI * s.r ** 2, ... } can return the raw area.", "createShape looks up creators[spec.type] and throws when missing.", "Round with Math.round(x * 100) / 100."],
   "solution": """
    const creators = {
      circle: (s) => Math.PI * s.r ** 2,
      square: (s) => s.side ** 2,
      rect: (s) => s.w * s.h
    };
    function createShape(spec) {
      const areaOf = creators[spec.type];
      if (!areaOf) throw new TypeError("Unknown shape: " + spec.type);
      const area = () => Math.round(areaOf(spec) * 100) / 100;
      return { type: spec.type, area, describe: () => spec.type + " area " + area() };
    }
    const specs = [{ type: "circle", r: 2 }, { type: "square", side: 3 }, { type: "rect", w: 2, h: 5 }];
    for (const s of specs) console.log(createShape(s).describe());
   """,
   "tests": [{"name": "Prints three shapes", "kind": "output", "expect": ["circle area 12.57", "square area 9", "rect area 10"]}, {"name": "Unknown type", "kind": "value", "expr": "(() => { try { createShape({ type: \"hexagon\" }); } catch (e) { return e.name + \": \" + e.message; } })()", "expect": "TypeError: Unknown shape: hexagon"}]},
  {"type": "C", "slug": "weather-service", "title": "A weather service", "objective": "Build a reusable service with an adapter, a cache and events.",
   "starter": """
    // createWeatherService({ fetchFn, emitter }) with:
    //   async current(city) -> { city, celsius, summary } (adapt the API's tempC/condition fields)
    //     caches by lower-case city name; emits "loaded" with the city on every network load
    //     throws Error("<city>: <server error message>") when the response is not ok
    // Use https://api.example.com/weather?city=<city>
    // Then: load Toronto, Toronto again, then Paris (unknown), and print the results and the events.
   """,
   "instructions": ["Write a tiny emitter (`on`, `emit`) and the service.", "Print `Toronto: 4°C Cloudy` twice, then the error message, then `network loads: Toronto`.", "Press **Run Tests**."],
   "sampleInput": "Toronto, Toronto, Paris", "expectedOutput": "Toronto: 4°C Cloudy\nToronto: 4°C Cloudy\nParis: No weather for Paris\nnetwork loads: Toronto",
   "hints": ["Read the error body: const body = await res.json(); throw new Error(city + \": \" + body.error);", "Use encodeURIComponent(city) in the URL.", "Collect the emitted cities in an array via emitter.on(\"loaded\", ...)."],
   "solution": """
    function createEmitter() {
      const handlers = {};
      return { on: (e, fn) => (handlers[e] ??= []).push(fn), emit: (e, d) => (handlers[e] || []).forEach((fn) => fn(d)) };
    }
    function createWeatherService({ fetchFn = fetch, emitter }) {
      const cache = new Map();
      const adapt = (data) => ({ city: data.city, celsius: data.tempC, summary: data.condition });
      return {
        async current(city) {
          const key = city.toLowerCase();
          if (cache.has(key)) return cache.get(key);
          const res = await fetchFn("https://api.example.com/weather?city=" + encodeURIComponent(city));
          const body = await res.json();
          if (!res.ok) throw new Error(city + ": " + body.error);
          const weather = adapt(body);
          cache.set(key, weather);
          emitter.emit("loaded", weather.city);
          return weather;
        }
      };
    }
    const emitter = createEmitter();
    const loads = [];
    emitter.on("loaded", (city) => loads.push(city));
    const weather = createWeatherService({ fetchFn: fetch, emitter });
    for (const city of ["Toronto", "toronto", "Paris"]) {
      try {
        const w = await weather.current(city);
        console.log(w.city + ": " + w.celsius + "°C " + w.summary);
      } catch (e) {
        console.log(e.message);
      }
    }
    console.log("network loads: " + loads.join(", "));
   """,
   "tests": [{"name": "Prints results and events", "kind": "output", "expect": ["Toronto: 4°C Cloudy", "Toronto: 4°C Cloudy", "Paris: No weather for Paris", "network loads: Toronto"]}, {"name": "Works with a fake fetch", "kind": "value", "expr": "createWeatherService({ fetchFn: async () => ({ ok: true, json: async () => ({ city: \"Test\", tempC: 1, condition: \"Fog\" }) }), emitter: createEmitter() }).current(\"Test\").then((w) => w.summary)", "expect": "Fog"}]}
 ],
 "prediction": {"code": "const rules = { a: (n) => n + 1, b: (n) => n * 2 };\nconst run = (name, n) => (rules[name] ?? ((x) => x))(n);\nconsole.log(run(\"b\", 5), run(\"c\", 5));\n", "question": "What is printed?", "options": ["10 5", "6 5", "10 undefined", "It throws"], "answer": 0, "explanation": "Strategy b doubles; the unknown strategy c falls back to the identity function."},
 "debugging": "debug-094",
 "scenario": {"title": "One product service, many pages", "text": "A store had product-fetching code copied into the catalogue, the cart and the search page, each with its own bugs. A single product service with caching and error handling, created once in main.js and passed to each page, removed three copies and made every page faster.", "code": "const service = { get: async (id) => ({ id, name: \"Notebook\" }) };\nconsole.log((await service.get(2)).name);\n"},
 "quiz": [
  Q("q-094-1", "Concept", "Which pattern notifies subscribers when something happens?", ["Factory", "Observer", "Adapter", "Strategy"], 1, ["Creates objects.", "Correct.", "Converts interfaces.", "Swaps algorithms."]),
  Q("q-094-2", "Concept", "What does an adapter do?", ["Creates singletons", "Converts one interface or data shape into the one your code expects", "Caches results", "Sorts data"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-094-3", "Identify the bug", "Why is this service hard to test?", ["It uses async", "It creates its own fetch and cache inside", "It returns objects", "It has two methods"], 1, ["Async is fine.", "Correct: inject them.", "Fine.", "Fine."], "function createService() { const cache = new Map(); return { get: (id) => fetch(\"/api/\" + id) }; }"),
  Q("q-094-4", "Predict the output", "How many network calls happen?", ["0", "1", "2", "3"], 1, ["The first get fetches.", "Correct: the second comes from the cache.", "Cached.", "No."], "await products.get(2); await products.get(2);"),
  Q("q-094-5", "Concept", "How is a singleton usually made in modern JavaScript?", ["A class with a static instance only", "A module that exports one instance", "A global variable", "It is impossible"], 1, ["Possible but more ceremony.", "Correct: modules run once.", "Avoid globals.", "It is possible."]),
  Q("q-094-6", "Compare two solutions", "A new discount rule is needed every month. Better?", ["Add another else if each month", "A strategy table keyed by rule name", "Copy the checkout function", "Hard-code in the UI"], 1, ["Grows forever.", "Correct.", "Duplication.", "Wrong layer."])
 ],
 "summary": ["Patterns give names to proven solutions.", "Factory, observer, strategy and adapter solve common problems.", "Services wrap one capability behind a small API.", "Inject dependencies so services can be reused and tested."],
 "relatedProject": "project-40", "next": "lesson-095",
 "prompts": PR("design patterns and services", "Explain the observer, strategy and adapter patterns using a newsroom as the analogy.", "Give me five problems and ask which pattern fits each.", "My event listeners keep firing after the view is closed.", "Create three exercises on factories, observers and injected services.", "Review my code for duplicated API logic that should be a service.")
}
D94 = {"id": "debug-094", "slug": "listener-never-removed", "lesson": "lesson-094", "level": 4, "category": "Patterns", "title": "Closed panels still update", "env": "worker",
 "problem": "A panel subscribes to store changes when it opens and should stop when it closes. After opening and closing it twice, each change is handled three times.",
 "reproduce": ["Press **Run Code**.", "Count the update lines for the final change.", "Check what close() does with the subscription."],
 "expected": "panel updated: 3\nlisteners: 1", "actual": "panel updated: 3 (three times)\nlisteners: 3",
 "broken": """
  function createStore() {
    const listeners = new Set();
    return {
      subscribe(fn) { listeners.add(fn); return () => listeners.delete(fn); },
      set(v) { listeners.forEach((fn) => fn(v)); },
      count: () => listeners.size
    };
  }
  const store = createStore();
  function openPanel() {
    store.subscribe((v) => console.log("panel updated: " + v));
    return { close() {} };
  }
  openPanel().close();
  openPanel().close();
  openPanel();
  store.set(3);
  console.log("listeners: " + store.count());
 """,
 "fixed": """
  function createStore() {
    const listeners = new Set();
    return {
      subscribe(fn) { listeners.add(fn); return () => listeners.delete(fn); },
      set(v) { listeners.forEach((fn) => fn(v)); },
      count: () => listeners.size
    };
  }
  const store = createStore();
  function openPanel() {
    const unsubscribe = store.subscribe((v) => console.log("panel updated: " + v));
    return { close() { unsubscribe(); } };
  }
  openPanel().close();
  openPanel().close();
  openPanel();
  store.set(3);
  console.log("listeners: " + store.count());
 """,
 "hints": ["What does subscribe return?", "An unsubscribe function, which close() never calls.", "Keep the returned function and call it in close()."],
 "tests": [{"name": "Only the open panel listens", "kind": "output", "expect": ["panel updated: 3", "listeners: 1"]}],
 "rootCause": "The panel ignored the unsubscribe function returned by subscribe, so every closed panel kept its listener.",
 "prevention": ["Always keep and call the unsubscribe function.", "Pair every subscribe with cleanup in close or destroy.", "Count listeners in tests."]}

# ------------------------------------------------------------------ Lesson 95
L95 = {
 "number": 95,
 "openingQuestion": "The code works, but every change takes a day and breaks something else. How do you improve its structure without changing what it does?",
 "objective": "Refactor safely in small steps: protect behaviour with tests, extract functions, replace conditionals with data, remove duplication and separate logic from input and output.",
 "prerequisites": ["lesson-092", "lesson-094"], "estimatedMinutes": 55, "skills": ["refactoring", "architecture"],
 "starter": {"code": "// Before: one function does everything\nfunction report(o) { let t = 0; for (let i = 0; i < o.length; i++) { if (o[i].s == \"paid\") t = t + o[i].a; } console.log(\"Total paid: \" + t); }\nreport([{ s: \"paid\", a: 20 }, { s: \"open\", a: 5 }, { s: \"paid\", a: 7.5 }]);\n\n// After: named, pure and separated\nconst paidTotal = (orders) => orders.filter((o) => o.status === \"paid\").reduce((sum, o) => sum + o.amount, 0);\nconsole.log(\"Total paid: \" + paidTotal([{ status: \"paid\", amount: 20 }, { status: \"open\", amount: 5 }, { status: \"paid\", amount: 7.5 }]));\n",
  "note": "Same output, clearer structure: that is refactoring."},
 "beginner": [
  "**Refactoring** means changing the structure of code without changing its behaviour. The output stays the same; the code becomes easier to read and change.",
  "Before refactoring, make sure you can tell if behaviour changed: write a few **tests** or record the current output for known inputs.",
  "Work in **small steps** and run the tests after each one: rename a variable, extract a function, remove a duplicate.",
  "Signs code needs refactoring (\"code smells\"): long functions, duplicated blocks, unclear names, deep nesting and functions that mix calculation with printing or DOM updates."
 ],
 "professional": [
  "**Characterization tests** capture what the code does now, even odd behaviour, so a refactor cannot change it by accident. Fix bugs in a separate step.",
  "Core moves: **extract function**, **rename**, **inline variable**, **replace conditional with lookup table or polymorphism**, **introduce parameter object**, **guard clauses** instead of nesting.",
  "Separate **pure logic** from **effects** (I/O, DOM, network, time). The logic becomes testable, and the effects shrink to a thin outer layer.",
  "Refactor when you are about to change the code anyway (\"make the change easy, then make the easy change\"). Never mix a refactor and a feature in one commit."
 ],
 "definitions": [
  {"term": "Refactoring", "definition": "Improving code structure without changing its external behaviour."},
  {"term": "Code smell", "definition": "A surface sign that code may need restructuring, such as duplication or long functions."},
  {"term": "Characterization test", "definition": "A test that records what existing code currently does, to protect it during changes."},
  {"term": "Extract function", "definition": "Moving a block of code into a named function and calling it."},
  {"term": "Guard clause", "definition": "An early return for special cases that removes nesting from the main path."}
 ],
 "visual": {"object": "object-072", "title": "Composition laboratory", "caption": "Pull a tangled function apart into small parts and check that the output never changes."},
 "examples": [
  EX("characterize", "Pin the behaviour first", "A tiny test helper records what the old code does before anything changes.", """
    function shippingOld(weight, country) {
      if (country == "CA") { if (weight > 5) { return 20; } else { return 10; } }
      else { if (weight > 5) { return 35; } else { return 18; } }
    }
    const cases = [[1, "CA"], [6, "CA"], [1, "US"], [6, "US"], [5, "CA"]];
    const expected = cases.map(([w, c]) => shippingOld(w, c));
    console.log("recorded:", expected);
    const RATES = { CA: { light: 10, heavy: 20 }, other: { light: 18, heavy: 35 } };
    function shipping(weight, country) {
      const rates = RATES[country] ?? RATES.other;
      return weight > 5 ? rates.heavy : rates.light;
    }
    const same = cases.every(([w, c], i) => shipping(w, c) === expected[i]);
    console.log("refactor keeps behaviour:", same);
   """, ["recorded: [10, 20, 18, 35, 10]", "refactor keeps behaviour: true"], ["Refactoring without any way to tell whether behaviour changed."], "Add a case with weight 5.5.", ["characterization tests", "lookup table"], "refactoring", "shipping calculator"),
  EX("guard-clauses", "Guard clauses instead of nesting", "Handle special cases first and return; the main path stays flat.", """
    function canCheckoutNested(cart, user) {
      if (user) {
        if (cart.items.length > 0) {
          if (!user.blocked) { return "ok"; } else { return "account blocked"; }
        } else { return "cart is empty"; }
      } else { return "please sign in"; }
    }
    function canCheckout(cart, user) {
      if (!user) return "please sign in";
      if (cart.items.length === 0) return "cart is empty";
      if (user.blocked) return "account blocked";
      return "ok";
    }
    const cases = [[{ items: [1] }, null], [{ items: [] }, {}], [{ items: [1] }, { blocked: true }], [{ items: [1] }, {}]];
    for (const [cart, user] of cases) console.log(canCheckout(cart, user), canCheckout(cart, user) === canCheckoutNested(cart, user));
   """, ["please sign in true", "cart is empty true", "account blocked true", "ok true"], ["Reordering guard clauses and changing which message wins."], "Add a check for a cart total over 1000.", ["guard clauses", "nesting"], "refactoring", "checkout", difficulty="intermediate"),
  EX("extract", "Extract functions and separate effects", "Calculation, formatting and output become three small parts.", """
    const orders = [{ customer: "Ada", items: [{ price: 4.5, qty: 2 }, { price: 24.99, qty: 1 }] }, { customer: "Ben", items: [{ price: 3.25, qty: 4 }] }];
    // before: everything mixed
    for (const o of orders) { let t = 0; for (const i of o.items) t += i.price * i.qty; if (t > 20) t = t * 0.95; console.log(o.customer + " owes $" + t.toFixed(2)); }
    // after: pure parts plus one thin output loop
    const subtotal = (items) => items.reduce((s, i) => s + i.price * i.qty, 0);
    const applyBulkDiscount = (total) => total > 20 ? total * 0.95 : total;
    const formatLine = (customer, amount) => customer + " owes $" + amount.toFixed(2);
    const lines = orders.map((o) => formatLine(o.customer, applyBulkDiscount(subtotal(o.items))));
    lines.forEach((l) => console.log(l));
   """, ["Ada owes $32.29", "Ben owes $13.00", "Ada owes $32.29", "Ben owes $13.00"], ["Extracting a function that still prints instead of returning."], "Write a quick test for applyBulkDiscount.", ["extract function", "pure functions"], "refactoring", "invoicing", difficulty="intermediate"),
  EX("duplication", "Remove duplication with a parameter", "Three near-identical functions become one.", """
    // before
    const byName = (list) => [...list].sort((a, b) => a.name.localeCompare(b.name));
    const byPrice = (list) => [...list].sort((a, b) => a.price - b.price);
    const byStock = (list) => [...list].sort((a, b) => a.stock - b.stock);
    // after
    const sortBy = (list, key) => [...list].sort((a, b) => typeof a[key] === "string" ? a[key].localeCompare(b[key]) : a[key] - b[key]);
    const res = await fetch("https://api.example.com/products?category=office");
    const products = await res.json();
    const names = (list) => list.map((p) => p.name).join(", ");
    console.log(names(sortBy(products, "price")), "|", names(byPrice(products)));
    console.log(names(sortBy(products, "name")) === names(byName(products)), names(sortBy(products, "stock")) === names(byStock(products)));
   """, ["Gel pens, Notebook | Gel pens, Notebook", "true true"], ["Removing duplication by adding many boolean flags instead of a clear parameter."], "Add a descending option.", ["duplication", "parameters"], "refactoring", "product table", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "refactor-changed-behaviour", "title": "The refactor changed the result", "objective": "Keep behaviour identical while refactoring.",
   "starter": """
    function gradeOld(score) {
      if (score >= 90) return "A";
      else if (score >= 80) return "B";
      else if (score >= 70) return "C";
      else return "F";
    }
    const BANDS = [[70, "C"], [80, "B"], [90, "A"]];
    function grade(score) {
      for (const [min, letter] of BANDS) if (score >= min) return letter;
      return "F";
    }
    const scores = [95, 85, 75, 65, 90];
    console.log(scores.map(grade).join(" "));
    console.log("same:", scores.every((s) => grade(s) === gradeOld(s)));
   """,
   "prediction": {"question": "What does the first line print?", "options": ["A B C F A", "C C C F C", "A A A F A", "F F F F F"], "answer": 1, "explanation": "The table is checked from the lowest band, so every score of 70 or more matches C first."},
   "instructions": ["Predict, then run.", "Fix the refactored `grade` so it matches `gradeOld` for every score (keep the table approach).", "Press **Run Tests**."],
   "sampleInput": "five scores", "expectedOutput": "A B C F A\nsame: true",
   "hints": ["Which band is checked first?", "The first matching band wins, so order matters.", "List the bands from highest minimum to lowest."],
   "solution": """
    function gradeOld(score) {
      if (score >= 90) return "A";
      else if (score >= 80) return "B";
      else if (score >= 70) return "C";
      else return "F";
    }
    const BANDS = [[90, "A"], [80, "B"], [70, "C"]];
    function grade(score) {
      for (const [min, letter] of BANDS) if (score >= min) return letter;
      return "F";
    }
    const scores = [95, 85, 75, 65, 90];
    console.log(scores.map(grade).join(" "));
    console.log("same:", scores.every((s) => grade(s) === gradeOld(s)));
   """,
   "tests": [{"name": "Matches the old behaviour", "kind": "output", "expect": ["A B C F A", "same: true"]}, {"name": "Boundary 80", "kind": "value", "expr": "grade(80)", "expect": "B"}]},
  {"type": "B", "slug": "flatten-nesting", "title": "Flatten the nesting", "objective": "Rewrite nested conditionals as guard clauses.",
   "starter": """
    function ticketPriceNested(age, isMember, day) {
      if (age !== undefined) {
        if (age >= 0) {
          if (age < 12) {
            return 5;
          } else {
            if (isMember) { return 8; } else { if (day === "Tue") { return 9; } else { return 12; } }
          }
        } else { throw new RangeError("age cannot be negative"); }
      } else { throw new TypeError("age is required"); }
    }
    // Write ticketPrice(age, isMember, day) with guard clauses and no else.
    // It must behave exactly like ticketPriceNested, including the errors.
    const cases = [[8, false, "Mon"], [30, true, "Mon"], [30, false, "Tue"], [30, false, "Sat"]];
    console.log(cases.map((c) => ticketPrice(...c)).join(", "));
   """,
   "instructions": ["Write `ticketPrice` using early returns and throws.", "Do not use `else`.", "Press **Run Tests**."],
   "sampleInput": "four visitors", "expectedOutput": "5, 8, 9, 12",
   "hints": ["Start with the error cases: if (age === undefined) throw ...", "Then if (age < 12) return 5; if (isMember) return 8;", "Finally return day === \"Tue\" ? 9 : 12;"],
   "solution": """
    function ticketPriceNested(age, isMember, day) {
      if (age !== undefined) {
        if (age >= 0) {
          if (age < 12) {
            return 5;
          } else {
            if (isMember) { return 8; } else { if (day === "Tue") { return 9; } else { return 12; } }
          }
        } else { throw new RangeError("age cannot be negative"); }
      } else { throw new TypeError("age is required"); }
    }
    function ticketPrice(age, isMember, day) {
      if (age === undefined) throw new TypeError("age is required");
      if (age < 0) throw new RangeError("age cannot be negative");
      if (age < 12) return 5;
      if (isMember) return 8;
      return day === "Tue" ? 9 : 12;
    }
    const cases = [[8, false, "Mon"], [30, true, "Mon"], [30, false, "Tue"], [30, false, "Sat"]];
    console.log(cases.map((c) => ticketPrice(...c)).join(", "));
   """,
   "tests": [{"name": "Same prices", "kind": "output", "expect": ["5, 8, 9, 12"]}, {"name": "Negative age", "kind": "value", "expr": "(() => { try { ticketPrice(-1); } catch (e) { return e.name; } })()", "expect": "RangeError"}, {"name": "Missing age", "kind": "value", "expr": "(() => { try { ticketPrice(); } catch (e) { return e.message; } })()", "expect": "age is required"}, {"name": "No else in ticketPrice", "kind": "check", "code": "const src = String(ticketPrice); return !/\\belse\\b/.test(src)", "expectText": "ticketPrice has no else"}]},
  {"type": "C", "slug": "refactor-report", "title": "Refactor a sales report", "objective": "Split a tangled function into tested parts without changing its output.",
   "starter": """
    const sales = [
      { rep: "Ada", region: "north", amount: 1200 }, { rep: "Ben", region: "south", amount: 800 },
      { rep: "Ada", region: "north", amount: 300 }, { rep: "Cy", region: "south", amount: 1500 },
      { rep: "Ben", region: "south", amount: 200 }
    ];
    function report(s) {
      var r = {};
      for (var i = 0; i < s.length; i++) { if (!r[s[i].rep]) r[s[i].rep] = 0; r[s[i].rep] = r[s[i].rep] + s[i].amount; }
      var k = Object.keys(r).sort(function (a, b) { return r[b] - r[a]; });
      for (var j = 0; j < k.length; j++) { var b = r[k[j]] >= 1000 ? " (bonus)" : ""; console.log((j + 1) + ". " + k[j] + ": $" + r[k[j]] + b); }
    }
    report(sales);
    // Refactor into: totalsByRep(sales) -> Map or object, rankReps(totals) -> [[rep, total], ...] highest first,
    // formatRank(index, rep, total) -> "1. Ada: $1500 (bonus)", and a new report(sales) that only prints.
    // The printed output must stay exactly the same.
   """,
   "instructions": ["Replace `report` with the three pure functions and a thin `report`.", "Keep the output identical (run the starter first and note it).", "Press **Run Tests**."],
   "sampleInput": "five sales", "expectedOutput": "1. Ada: $1500 (bonus)\n2. Cy: $1500 (bonus)\n3. Ben: $1000 (bonus)",
   "hints": ["Ties keep their original order because sort is stable: Ada was totalled before Cy, so Ada stays first.", "totalsByRep can use reduce into an object; rankReps sorts Object.entries by total descending.", "formatRank(i, rep, total) => `${i + 1}. ${rep}: $${total}` + (total >= 1000 ? \" (bonus)\" : \"\")"],
   "solution": """
    const sales = [
      { rep: "Ada", region: "north", amount: 1200 }, { rep: "Ben", region: "south", amount: 800 },
      { rep: "Ada", region: "north", amount: 300 }, { rep: "Cy", region: "south", amount: 1500 },
      { rep: "Ben", region: "south", amount: 200 }
    ];
    const totalsByRep = (list) => list.reduce((totals, s) => ({ ...totals, [s.rep]: (totals[s.rep] ?? 0) + s.amount }), {});
    const rankReps = (totals) => Object.entries(totals).sort((a, b) => b[1] - a[1]);
    const formatRank = (index, rep, total) => (index + 1) + ". " + rep + ": $" + total + (total >= 1000 ? " (bonus)" : "");
    function report(list) {
      rankReps(totalsByRep(list)).forEach(([rep, total], i) => console.log(formatRank(i, rep, total)));
    }
    report(sales);
   """,
   "tests": [{"name": "Output unchanged", "kind": "output", "expect": ["1. Ada: $1500 (bonus)", "2. Cy: $1500 (bonus)", "3. Ben: $1000 (bonus)"]}, {"name": "totalsByRep is pure", "kind": "value", "expr": "totalsByRep([{ rep: \"X\", amount: 5 }, { rep: \"X\", amount: 7 }])", "expect": {"X": 12}}, {"name": "formatRank without bonus", "kind": "value", "expr": "formatRank(3, \"Dee\", 999)", "expect": "4. Dee: $999"}]}
 ],
 "prediction": {"code": "const a = (n) => n > 10 ? \"big\" : \"small\";\nconst b = (n) => { if (n >= 10) return \"big\"; return \"small\"; };\nconsole.log([5, 10, 15].every((n) => a(n) === b(n)));\n", "question": "Is b a safe refactor of a?", "options": ["true: same behaviour", "false: they differ at 10", "It throws", "true, but only for 5"], "answer": 1, "explanation": "At exactly 10, a returns small and b returns big. A boundary case caught the change."},
 "debugging": "debug-095",
 "scenario": {"title": "Changing the tax rules", "text": "A team had to add a new tax rule to a 300-line checkout function. They first wrote characterization tests for twenty real orders, then extracted the tax calculation into its own pure function in small, tested steps. Adding the new rule became a two-line change with a clear test.", "code": "const tax = (subtotal, region) => region === \"ON\" ? subtotal * 0.13 : subtotal * 0.05;\nconsole.log(tax(100, \"ON\"), tax(100, \"AB\"));\n"},
 "quiz": [
  Q("q-095-1", "Concept", "What does refactoring change?", ["Behaviour", "Structure, not behaviour", "Both", "Only names"], 1, ["It should not.", "Correct.", "Behaviour stays.", "Names are one kind of change."]),
  Q("q-095-2", "Concept", "What should you have before refactoring?", ["A new feature", "Tests or recorded outputs that show behaviour", "A new framework", "Nothing"], 1, ["Keep features separate.", "Correct.", "Unneeded.", "Risky."]),
  Q("q-095-3", "Identify the bug", "Why did the refactor change results?", ["The table is sorted the wrong way, so the first match is the lowest band", "for...of is wrong", "Arrays are slow", "Missing semicolon"], 0, ["Correct.", "It is fine.", "No.", "No."], "const BANDS = [[70, \"C\"], [80, \"B\"], [90, \"A\"]];"),
  Q("q-095-4", "Concept", "What is a guard clause?", ["A try/catch", "An early return for a special case", "A security feature", "A loop"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-095-5", "Concept", "Why separate pure logic from effects?", ["It runs faster", "Logic can be tested and reused without I/O", "It is required by browsers", "To use more files"], 1, ["Not the reason.", "Correct.", "No.", "Not a goal."]),
  Q("q-095-6", "Compare two solutions", "Best way to combine a refactor and a new feature?", ["One big commit", "Refactor first in its own commit, then add the feature", "Feature first, never refactor", "Skip tests"], 1, ["Hard to review and revert.", "Correct.", "Code decays.", "Risky."])
 ],
 "summary": ["Refactoring improves structure without changing behaviour.", "Protect behaviour with tests before you start.", "Work in small steps: extract, rename, flatten, de-duplicate.", "Separate pure logic from input and output."],
 "relatedProject": "project-34", "next": "lesson-096",
 "prompts": PR("refactoring and separation of concerns", "Explain refactoring using reorganizing a kitchen without changing the menu as the analogy.", "Give me five before and after snippets and ask whether behaviour changed.", "My refactor broke an edge case I did not notice.", "Create three exercises on extracting functions, guard clauses and lookup tables.", "Review this function and suggest a safe sequence of refactoring steps.")
}
D95 = {"id": "debug-095", "slug": "extracted-function-mutates", "lesson": "lesson-095", "level": 4, "category": "Refactoring", "title": "The refactor changed the original data", "env": "worker",
 "problem": "A sorting step was extracted into its own function during a refactor. Now the original list order is lost, and the \"as entered\" view shows the sorted order.",
 "reproduce": ["Press **Run Code**.", "Compare the two lines.", "Check whether the extracted function changes its input."],
 "expected": "as entered: Pens, Lamp, Mug\nby price: Pens, Mug, Lamp", "actual": "as entered: Pens, Mug, Lamp\nby price: Pens, Mug, Lamp",
 "broken": """
  const items = [{ name: "Pens", price: 3.25 }, { name: "Lamp", price: 24.99 }, { name: "Mug", price: 9.75 }];
  function sortedByPrice(list) {
    return list.sort((a, b) => a.price - b.price);
  }
  const names = (list) => list.map((i) => i.name).join(", ");
  const byPrice = sortedByPrice(items);
  console.log("as entered: " + names(items));
  console.log("by price: " + names(byPrice));
 """,
 "fixed": """
  const items = [{ name: "Pens", price: 3.25 }, { name: "Lamp", price: 24.99 }, { name: "Mug", price: 9.75 }];
  function sortedByPrice(list) {
    return [...list].sort((a, b) => a.price - b.price);
  }
  const names = (list) => list.map((i) => i.name).join(", ");
  const byPrice = sortedByPrice(items);
  console.log("as entered: " + names(items));
  console.log("by price: " + names(byPrice));
 """,
 "hints": ["Does sort return a new array?", "No: it sorts in place and returns the same array.", "Copy first: [...list].sort(...) or list.toSorted(...)."],
 "tests": [{"name": "Original order kept", "kind": "output", "expect": ["as entered: Pens, Lamp, Mug", "by price: Pens, Mug, Lamp"]}],
 "rootCause": "The extracted function called sort on its argument, which reorders the caller's array in place, so the refactor introduced a side effect.",
 "prevention": ["Keep extracted functions pure: copy before sorting or changing.", "Run the characterization tests after every refactoring step.", "Prefer toSorted, toReversed and spread copies."]}

if __name__ == "__main__":
    for L in (L91, L92, L93, L94, L95): write_lesson(L)
    for D in (D91, D92, D93, D94, D95): write_debug(D)
    print("module 19 written")
