"""Module 21 · Professional Development Tools (Lessons 101–105)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR
from lv3 import DEX

TOOL_NOTE = "The code runner cannot open your editor or terminal, so these examples model what the tools do with small, runnable JavaScript. Try the real tool alongside each example."

# ------------------------------------------------------------------ Lesson 101
L101 = {
 "number": 101,
 "openingQuestion": "Professional developers spend most of their day in an editor. Which of its features actually catch bugs before you ever press Run?",
 "objective": "Use a professional editor well: JSDoc for IntelliSense, formatting, linting, project-wide search and replace, workspace settings and the built-in debugger.",
 "prerequisites": ["lesson-095"], "estimatedMinutes": 45, "skills": ["dev-tools", "editor"],
 "starter": {"code": "/**\n * Adds tax to a price.\n * @param {number} price  Price before tax.\n * @param {number} [rate=0.13]  Tax rate as a fraction.\n * @returns {number} Price including tax, rounded to cents.\n */\nfunction withTax(price, rate = 0.13) {\n  return Math.round(price * (1 + rate) * 100) / 100;\n}\nconsole.log(withTax(20));\nconsole.log(withTax(20, 0.05));\n",
  "note": TOOL_NOTE + " In VS Code, hover over withTax to see this documentation appear."},
 "beginner": [
  "**VS Code** (Visual Studio Code) is a free editor used by most JavaScript developers. Open a whole **folder** (your project), not single files, so the editor understands how files relate.",
  "**IntelliSense** suggests names and shows documentation as you type. A `/** ... */` **JSDoc** comment above a function tells it the parameter types and what the function returns.",
  "A **formatter** (such as Prettier) fixes spacing and line breaks on save, and a **linter** (such as ESLint) points out likely bugs, like `==` or unused variables, with a squiggly underline.",
  "**Search across files** (Ctrl/⌘ + Shift + F) finds every use of a name; **rename symbol** (F2) changes a name everywhere safely."
 ],
 "professional": [
  "Commit editor settings with the project in `.vscode/settings.json` (and `extensions.json` for recommended extensions) so the whole team formats and lints the same way.",
  "Add `// @ts-check` to a JavaScript file (or `checkJs` in jsconfig.json) and the editor type-checks it using your JSDoc, catching wrong argument types without converting to TypeScript.",
  "Use the built-in debugger instead of scattered console.log: set breakpoints, step over and into calls, watch expressions, and inspect the call stack. A `debugger;` statement pauses there when DevTools or the debugger is attached.",
  "Learn a handful of keyboard shortcuts (command palette, go to definition, multi-cursor, quick fix). Speed comes from not leaving the keyboard, not from typing faster."
 ],
 "definitions": [
  {"term": "IntelliSense", "definition": "Editor completions, parameter hints and documentation shown while you type."},
  {"term": "JSDoc", "definition": "A comment format (/** ... */ with @param and @returns tags) that documents code and gives editors type information."},
  {"term": "Formatter", "definition": "A tool that rewrites code layout consistently, such as Prettier."},
  {"term": "Linter", "definition": "A tool that analyses code for likely bugs and style problems, such as ESLint."},
  {"term": "Breakpoint", "definition": "A marker that pauses running code at a line so you can inspect values."}
 ],
 "visual": {"object": "object-093", "title": "Regression investigation studio", "caption": "Work through a bug with the same steps an editor's debugger supports: reproduce, pause, inspect, fix and re-run."},
 "examples": [
  EX("jsdoc", "Documentation the editor can read", "JSDoc tags describe parameters and results; editors show them as hints, and a quick check can catch wrong calls.", """
    /**
     * Formats a price for display.
     * @param {number} amount  The amount in dollars.
     * @param {string} [currency="USD"]  An ISO currency code.
     * @returns {string}
     */
    function formatPrice(amount, currency = "USD") {
      if (typeof amount !== "number") throw new TypeError("amount must be a number, got " + typeof amount);
      return new Intl.NumberFormat("en-US", { style: "currency", currency }).format(amount);
    }
    console.log(formatPrice(24.99));
    console.log(formatPrice(9.5, "EUR"));
    try { formatPrice("12"); } catch (e) { console.log(e.message); }
   """, ["$24.99", "€9.50", "amount must be a number, got string"], ["Writing JSDoc that no longer matches the code after a change."], "Add a @throws tag and a third parameter for the locale.", ["JSDoc", "@param", "@returns"], "editor", "shop"),
  EX("mini-linter", "What a linter does", "A linter reads source text and reports rules it breaks, with line numbers.", """
    const source = `let total = 0
    if (total == "0") console.log("empty")
    var unused = 5
    console.log(total)`;
    const rules = [
      { id: "eqeqeq", test: (line) => /[^=!]==[^=]/.test(line), message: "Use === instead of ==" },
      { id: "no-var", test: (line) => /\\bvar\\s/.test(line), message: "Use let or const instead of var" },
      { id: "semi", test: (line) => line.trim() && !/[;{}]$/.test(line.trim()), message: "Missing semicolon" }
    ];
    source.split("\\n").forEach((line, i) => {
      for (const rule of rules) if (rule.test(line)) console.log(`line ${i + 1}  ${rule.id.padEnd(7)} ${rule.message}`);
    });
   """, ["line 1  semi    Missing semicolon", "line 2  eqeqeq  Use === instead of ==", "line 2  semi    Missing semicolon", "line 3  no-var  Use let or const instead of var", "line 3  semi    Missing semicolon", "line 4  semi    Missing semicolon"], ["Turning off lint rules instead of reading why they fire."], "Add a rule that flags console.log.", ["linting", "static analysis"], "editor", "code quality", difficulty="intermediate"),
  EX("find-in-files", "Search and replace across a project", "Find in Files with a regular expression, then a safe whole-word rename.", """
    const files = {
      "src/cart.js": "export function cartTotal(items) {\\n  return items.reduce((s, i) => s + i.price, 0);\\n}",
      "src/ui.js": "import { cartTotal } from './cart.js';\\nshow(cartTotal(items));",
      "src/report.js": "const cartTotalLabel = 'Total';"
    };
    function find(files, re) {
      const hits = [];
      for (const [name, text] of Object.entries(files)) text.split("\\n").forEach((line, i) => { if (re.test(line)) hits.push(name + ":" + (i + 1)); });
      return hits;
    }
    console.log("plain search:", find(files, /cartTotal/));
    console.log("whole word:  ", find(files, /\\bcartTotal\\b/));
    const renamed = Object.fromEntries(Object.entries(files).map(([n, t]) => [n, t.replace(/\\bcartTotal\\b/g, "orderTotal")]));
    console.log(renamed["src/ui.js"].split("\\n")[1], "|", renamed["src/report.js"]);
   """, ["plain search: [\"src/cart.js:1\", \"src/ui.js:1\", \"src/ui.js:2\", \"src/report.js:1\"]", "whole word:   [\"src/cart.js:1\", \"src/ui.js:1\", \"src/ui.js:2\"]", "show(orderTotal(items)); | const cartTotalLabel = 'Total';"], ["A plain text replace that also changes longer names containing the word."], "Use the editor's Rename Symbol (F2) on a real project and compare.", ["regular expressions", "rename"], "editor", "refactoring", difficulty="intermediate"),
  EX("settings", "Shared workspace settings", "Committed settings make every teammate's editor behave the same; a quick check finds missing ones.", """
    const settingsJson = `{
      "editor.formatOnSave": true,
      "editor.tabSize": 2,
      "editor.defaultFormatter": "esbenp.prettier-vscode",
      "files.eol": "\\\\n"
    }`;
    const required = { "editor.formatOnSave": true, "editor.tabSize": 2, "eslint.validate": ["javascript"] };
    const settings = JSON.parse(settingsJson);
    for (const [key, want] of Object.entries(required)) {
      const have = settings[key];
      console.log((JSON.stringify(have) === JSON.stringify(want) ? "ok      " : "missing ") + key + (have === undefined ? "" : " = " + JSON.stringify(have)));
    }
   """, ["ok      editor.formatOnSave = true", "ok      editor.tabSize = 2", "missing eslint.validate"], ["Each developer configuring the editor differently, so every commit reformats other people's code."], "Add a check for files.trimTrailingWhitespace.", ["settings.json", "team conventions"], "editor", "team setup", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "comment-lint", "title": "The linter flags comments", "objective": "Make a lint rule ignore commented-out lines.",
   "starter": """
    const source = ["const a = 1;", "// console.log('debug');", "console.log(a);", "  // console.log(a);"];
    function noConsole(lines) {
      const hits = [];
      lines.forEach((line, i) => { if (line.includes("console.log")) hits.push(i + 1); });
      return hits;
    }
    console.log("console.log on lines:", noConsole(source));
   """,
   "prediction": {"question": "Which lines does the starter report?", "options": ["[3]", "[2, 3, 4]", "[2, 4]", "[]"], "answer": 1, "explanation": "It checks the raw text, so commented lines count too."},
   "instructions": ["Predict, then run.", "Skip lines whose trimmed text starts with `//`, so only line 3 is reported.", "Press **Run Tests**."],
   "sampleInput": "four lines", "expectedOutput": "console.log on lines: [3]",
   "hints": ["Which lines are comments?", "A comment line starts with // after any spaces.", "if (line.trim().startsWith(\"//\")) return;"],
   "solution": """
    const source = ["const a = 1;", "// console.log('debug');", "console.log(a);", "  // console.log(a);"];
    function noConsole(lines) {
      const hits = [];
      lines.forEach((line, i) => {
        if (line.trim().startsWith("//")) return;
        if (line.includes("console.log")) hits.push(i + 1);
      });
      return hits;
    }
    console.log("console.log on lines:", noConsole(source));
   """,
   "tests": [{"name": "Only real calls", "kind": "output", "expect": ["console.log on lines: [3]"]}, {"name": "Indented code still counts", "kind": "value", "expr": "noConsole([\"  console.log(1)\"])", "expect": [1]}]},
  {"type": "B", "slug": "find-in-files", "title": "Find in Files", "objective": "Search several files and report file:line matches.",
   "starter": """
    // findInFiles(files, word) returns lines like "src/a.js:2: total += price" for every line
    // containing word as a WHOLE word (not part of a longer name). Trim the line text.
    const files = {
      "src/a.js": "let total = 0;\\n  total += price;\\nconst subtotal = 1;",
      "src/b.js": "export { total };"
    };
    for (const hit of findInFiles(files, "total")) console.log(hit);
   """,
   "instructions": ["Write `findInFiles(files, word)` returning an array of strings.", "Build a RegExp with `\\\\b` word boundaries from the word.", "Press **Run Tests**."],
   "sampleInput": "two files", "expectedOutput": "src/a.js:1: let total = 0;\nsrc/a.js:2: total += price;\nsrc/b.js:1: export { total };",
   "hints": ["const re = new RegExp(\"\\\\b\" + word + \"\\\\b\");", "Split each file's text on \\n and keep the line index.", "hits.push(name + \":\" + (i + 1) + \": \" + line.trim())"],
   "solution": """
    function findInFiles(files, word) {
      const re = new RegExp("\\\\b" + word + "\\\\b");
      const hits = [];
      for (const [name, text] of Object.entries(files)) {
        text.split("\\n").forEach((line, i) => { if (re.test(line)) hits.push(name + ":" + (i + 1) + ": " + line.trim()); });
      }
      return hits;
    }
    const files = {
      "src/a.js": "let total = 0;\\n  total += price;\\nconst subtotal = 1;",
      "src/b.js": "export { total };"
    };
    for (const hit of findInFiles(files, "total")) console.log(hit);
   """,
   "tests": [{"name": "Prints whole-word hits", "kind": "output", "expect": ["src/a.js:1: let total = 0;", "src/a.js:2: total += price;", "src/b.js:1: export { total };"]}, {"name": "No match", "kind": "value", "expr": "findInFiles({ \"x.js\": \"subtotal\" }, \"total\")", "expect": []}]},
  {"type": "C", "slug": "mini-formatter", "title": "A tiny formatter", "objective": "Apply formatting rules the way Format on Save does.",
   "starter": """
    // format(text) applies these rules, in order:
    //  1. tabs at the start of a line become 2 spaces each
    //  2. trailing spaces are removed from every line
    //  3. more than one blank line in a row becomes one blank line
    //  4. the file ends with exactly one newline
    const messy = "function hi() {\\n\\treturn 1;   \\n}\\n\\n\\n\\nhi();  \\n\\n";
    console.log(JSON.stringify(format(messy)));
   """,
   "instructions": ["Write `format(text)` as a pure function.", "Apply the rules in the order listed.", "Press **Run Tests**."],
   "sampleInput": "messy source", "expectedOutput": "\"function hi() {\\n  return 1;\\n}\\n\\nhi();\\n\"",
   "hints": ["line.replace(/^\\t+/, (tabs) => \"  \".repeat(tabs.length))", "Remove trailing spaces with /[ \\t]+$/.", "Collapse blank lines with /\\n{3,}/g → \"\\n\\n\", then trim the end and add one \\n."],
   "solution": """
    function format(text) {
      const lines = text.split("\\n").map((line) => line.replace(/^\\t+/, (tabs) => "  ".repeat(tabs.length)).replace(/[ \\t]+$/, ""));
      return lines.join("\\n").replace(/\\n{3,}/g, "\\n\\n").replace(/\\s+$/, "") + "\\n";
    }
    const messy = "function hi() {\\n\\treturn 1;   \\n}\\n\\n\\n\\nhi();  \\n\\n";
    console.log(JSON.stringify(format(messy)));
   """,
   "tests": [{"name": "Formats the file", "kind": "output", "expect": ["\"function hi() {\\n  return 1;\\n}\\n\\nhi();\\n\""]}, {"name": "Formatting twice changes nothing", "kind": "value", "expr": "format(format(\"a  \\n\\n\\n\\tb\")) === format(\"a  \\n\\n\\n\\tb\")", "expect": True}]}
 ],
 "prediction": {"code": "/** @param {number} n */\nfunction double(n) { return n * 2; }\nconsole.log(double(\"4\"));\n", "question": "What is printed?", "options": ["8", "\"44\"", "A type error at runtime", "NaN"], "answer": 0, "explanation": "JSDoc does not change how code runs: \"4\" * 2 is 8. With // @ts-check the editor would underline the call before you run it."},
 "debugging": "debug-101",
 "scenario": {"title": "Joining a team's project", "text": "On their first day, a developer clones the team repository and VS Code suggests the recommended ESLint and Prettier extensions from .vscode/extensions.json. Format on save and the shared lint rules mean their first pull request has no style comments, only feedback on the actual change.", "code": "const recommended = [\"dbaeumer.vscode-eslint\", \"esbenp.prettier-vscode\"];\nconsole.log(recommended.length + \" recommended extensions\");\n"},
 "quiz": [
  Q("q-101-1", "Concept", "What does a linter do?", ["Runs your tests", "Reports likely bugs and rule breaks in source code", "Formats spacing only", "Deploys code"], 1, ["That is a test runner.", "Correct.", "That is a formatter.", "No."]),
  Q("q-101-2", "Concept", "Why commit .vscode/settings.json?", ["To share your theme", "So every teammate formats and lints the same way", "It is required by Git", "To speed up the editor"], 1, ["Themes are personal.", "Correct.", "No.", "No."]),
  Q("q-101-3", "Predict the output", "Does a JSDoc @param {number} stop a string being passed at runtime?", ["Yes", "No: it only informs the editor and checkers", "Only in strict mode", "Only in Node"], 1, ["Comments never run.", "Correct.", "No.", "No."]),
  Q("q-101-4", "Identify the bug", "Why did the rename break the reportLabel variable?", ["Search is case-insensitive", "A plain text replace matched part of a longer name", "The editor crashed", "Files were not saved"], 1, ["Not the cause.", "Correct: use whole-word matching or Rename Symbol.", "No.", "No."], "text.replaceAll(\"report\", \"summary\")"),
  Q("q-101-5", "Concept", "What does a breakpoint do?", ["Deletes a line", "Pauses execution so you can inspect values", "Throws an error", "Comments out code"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-101-6", "Compare two solutions", "Finding a bug in a loop. Which is usually faster?", ["Adding twenty console.log lines", "A breakpoint with watch expressions", "Rewriting the loop", "Guessing"], 1, ["Works but noisy.", "Correct.", "Risky.", "No."])
 ],
 "summary": ["Open the project folder so the editor understands your code.", "JSDoc gives IntelliSense and optional type checking.", "Formatters fix layout; linters catch likely bugs.", "Share settings and use the debugger instead of guesswork."],
 "relatedProject": "project-41", "next": "lesson-102",
 "prompts": PR("using a professional code editor", "Explain linters, formatters and JSDoc using a spell checker and a style guide as the analogy.", "Give me five lint warnings and ask what each one prevents.", "My editor reformats files differently from my teammate's.", "Create three exercises on JSDoc, regex search and formatting rules.", "Review my .vscode/settings.json and suggest shared settings for a JavaScript team.")
}
D101 = {"id": "debug-101", "slug": "settings-trailing-comma", "lesson": "lesson-101", "level": 5, "category": "Editor tooling", "title": "The settings file will not load", "env": "worker",
 "problem": "A script reads the team's settings file to check formatOnSave, but it crashes before printing anything useful.",
 "reproduce": ["Press **Run Code**.", "Read the error message and its position.", "Look at the end of the settings text."],
 "expected": "formatOnSave: true", "actual": "SyntaxError: … JSON …",
 "broken": """
  const settingsText = `{
    "editor.formatOnSave": true,
    "editor.tabSize": 2,
  }`;
  let line;
  try { line = "formatOnSave: " + JSON.parse(settingsText)["editor.formatOnSave"]; }
  catch (e) { line = e.name + ": the settings are not valid JSON"; }
  console.log(line);
 """,
 "fixed": """
  const settingsText = `{
    "editor.formatOnSave": true,
    "editor.tabSize": 2
  }`;
  let line;
  try { line = "formatOnSave: " + JSON.parse(settingsText)["editor.formatOnSave"]; }
  catch (e) { line = e.name + ": the settings are not valid JSON"; }
  console.log(line);
 """,
 "hints": ["What does JSON allow after the last property?", "Nothing: JSON has no trailing commas (VS Code's own reader is more forgiving).", "Remove the comma after the last value."],
 "tests": [{"name": "Reads the setting", "kind": "output", "expect": ["formatOnSave: true"]}],
 "rootCause": "The settings text had a trailing comma. VS Code tolerates that in its own files, but standard JSON.parse does not.",
 "prevention": ["Keep shared config files strictly valid JSON when tools other than the editor read them.", "Let the formatter fix trailing commas on save.", "Validate config files in CI."]}

# ------------------------------------------------------------------ Lesson 102
L102 = {
 "number": 102,
 "openingQuestion": "A page looks wrong, a request fails, and the console is full of messages. Where do professionals look first, and how do they find the cause quickly?",
 "objective": "Use browser DevTools effectively: console methods, the Elements panel, the Network panel, breakpoints and the Performance tools.",
 "prerequisites": ["lesson-101", "lesson-085"], "estimatedMinutes": 50, "skills": ["dev-tools", "debugging"],
 "starter": {"code": "const orders = [{ id: \"ord-1\", total: 33.99, status: \"paid\" }, { id: \"ord-2\", total: 9.75, status: \"pending\" }];\nconsole.table(orders);\nconsole.group(\"Totals\");\nconsole.log(\"paid:\", orders.filter((o) => o.status === \"paid\").length);\nconsole.groupEnd();\nconsole.count(\"render\");\nconsole.count(\"render\");\n",
  "note": "Open your own browser's DevTools (F12, or ⌘ + Option + I on a Mac) to try each panel on a real page."},
 "beginner": [
  "**DevTools** are built into every browser. Open them with F12 (or ⌘ + Option + I). The main panels are **Console**, **Elements**, **Sources**, **Network** and **Performance**.",
  "The **Console** shows logs and errors and lets you run JavaScript. Besides `console.log` there are `console.table`, `console.group`, `console.count`, `console.warn` and `console.error`.",
  "The **Elements** panel shows the live DOM and the CSS applied to each element. You can edit both to try changes before writing code.",
  "The **Network** panel lists every request with its status, size and timing. Click one to see headers, the request body and the response."
 ],
 "professional": [
  "In **Sources**, set breakpoints (including conditional ones and breakpoints on DOM changes or on any caught exception), then step through code and watch values change.",
  "Filter the Network panel by type or text, disable the cache, and throttle to a slow connection to see what real users on mobile networks experience.",
  "The **Performance** panel records a timeline of scripting, rendering and painting; long tasks (over 50 ms) show where the page stops responding. `performance.mark` labels appear in it.",
  "Use `console.assert` for invariants and `console.error` for real problems so they stand out; remove noisy debug logs before committing."
 ],
 "definitions": [
  {"term": "DevTools", "definition": "The developer tools built into a browser for inspecting and debugging pages."},
  {"term": "Console panel", "definition": "Shows logged messages and errors and runs JavaScript in the page."},
  {"term": "Elements panel", "definition": "Shows and edits the live DOM tree and the CSS applied to it."},
  {"term": "Network panel", "definition": "Lists every request the page makes, with headers, bodies, status and timing."},
  {"term": "Long task", "definition": "Main-thread work longer than 50 ms, which delays input and rendering."}
 ],
 "visual": {"object": "object-096", "title": "Performance measurement laboratory", "caption": "Mark, measure and compare pieces of code, as the Performance panel does on a real page."},
 "examples": [
  EX("console-methods", "More than console.log", "Tables, groups, counters and assertions make console output easier to read.", """
    const users = [{ name: "Ada", role: "admin" }, { name: "Ben", role: "editor" }];
    console.table(users);
    console.group("Permissions check");
    for (const u of users) {
      console.count("checked");
      console.assert(u.role === "admin", u.name + " is not an admin");
    }
    console.groupEnd();
    console.warn("2 users checked");
   """, ["│ (index) │ name  │ role     │\n├─────────┼───────┼──────────┤\n│ 0       │ \"Ada\" │ \"admin\"  │\n│ 1       │ \"Ben\" │ \"editor\" │", "Permissions check", "  checked: 1", "  checked: 2", "  Assertion failed: Ben is not an admin", "2 users checked"], ["Logging huge objects instead of the few values you need."], "Add console.error for a user with no role.", ["console.table", "console.group", "console.assert"], "devtools", "admin dashboard"),
  DEX("inspect-dom", "Inspecting elements from code", "What the Elements panel shows: attributes, classes and computed styles.", "<button id=\"buy\" class=\"btn primary\" disabled>Buy now</button>", """
    const btn = document.querySelector("#buy");
    console.log(btn.outerHTML);
    console.log("classes:", [...btn.classList].join(", "));
    console.log("disabled:", btn.disabled, "| cursor:", getComputedStyle(btn).cursor);
    btn.disabled = false;
    console.log("after edit:", btn.outerHTML);
   """, ["<button id=\"buy\" class=\"btn primary\" disabled=\"\">Buy now</button>", "classes: btn, primary", "disabled: true | cursor: not-allowed", "after edit: <button id=\"buy\" class=\"btn primary\">Buy now</button>"], ["Editing in the Elements panel and forgetting that a reload throws the change away."], "Log the button's computed background colour.", ["outerHTML", "getComputedStyle"], "devtools", "checkout page", css=".btn:disabled { cursor: not-allowed; }", api="DOM"),
  EX("network-log", "What the Network panel records", "Wrapping fetch shows the same details: method, URL, status and timing.", """
    const log = [];
    async function loggedFetch(url, options = {}) {
      const started = performance.now();
      const res = await fetch(url, options);
      log.push({ method: options.method || "GET", path: new URL(url).pathname, status: res.status, slow: performance.now() - started > 100 });
      return res;
    }
    await loggedFetch("https://api.example.com/products/1");
    await loggedFetch("https://api.example.com/products/99");
    await loggedFetch("https://api.example.com/slow?ms=150");
    await loggedFetch("https://api.example.com/todos", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" });
    for (const r of log) console.log(r.method.padEnd(5), r.path.padEnd(13), r.status, r.slow ? "(slow)" : "");
   """, ["GET   /products/1   200 ", "GET   /products/99  404 ", "GET   /slow         200 (slow)", "POST  /todos        422 "], ["Assuming the page made the request you think it did, without checking the Network panel."], "Also record the response's content-type.", ["Network panel", "status codes"], "devtools", "API debugging", difficulty="intermediate"),
  EX("performance-marks", "Marks and measures", "Named marks appear in the Performance panel and can be read from code.", """
    performance.mark("render-start");
    let html = "";
    for (let i = 0; i < 2000; i++) html += "<li>Item " + i + "</li>";
    performance.mark("render-end");
    const m = performance.measure("render list", "render-start", "render-end");
    console.log(m.name, "| entry type:", m.entryType, "| has duration:", m.duration >= 0);
    console.log("long task?", m.duration > 50 ? "yes: split the work" : "no");
    console.log("html length:", html.length);
   """, ["render list | entry type: measure | has duration: true", "long task? no", "html length: 34890"], ["Timing with Date.now(), which has coarse resolution."], "Measure a loop of 10 million and see whether it is a long task.", ["performance.mark", "performance.measure"], "devtools", "performance tuning", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "assert-inverted", "title": "The assertion fires for the wrong items", "objective": "Use console.assert correctly.",
   "starter": """
    const stock = [{ name: "Lamp", qty: 3 }, { name: "Mug", qty: -1 }, { name: "Pen", qty: 0 }];
    for (const item of stock) console.assert(item.qty < 0, item.name + " has negative stock");
   """,
   "prediction": {"question": "Which items produce an assertion message?", "options": ["Mug", "Lamp and Pen", "All three", "None"], "answer": 1, "explanation": "console.assert prints when the condition is FALSE. The condition should describe what must be true."},
   "instructions": ["Predict, then run.", "Rewrite the condition so it states what must be true (quantity is not negative), so only Mug is reported.", "Press **Run Tests**."],
   "sampleInput": "three items", "expectedOutput": "Assertion failed: Mug has negative stock",
   "hints": ["When does console.assert print?", "When its first argument is falsy.", "console.assert(item.qty >= 0, ...)"],
   "solution": """
    const stock = [{ name: "Lamp", qty: 3 }, { name: "Mug", qty: -1 }, { name: "Pen", qty: 0 }];
    for (const item of stock) console.assert(item.qty >= 0, item.name + " has negative stock");
   """,
   "tests": [{"name": "Only Mug is reported", "kind": "output", "expect": ["Assertion failed: Mug has negative stock"]}]},
  {"type": "B", "slug": "request-summary", "title": "Summarise a network log", "objective": "Analyse requests the way the Network panel's filters do.",
   "starter": """
    const requests = [
      { url: "/api/products", status: 200, ms: 120, kb: 14 },
      { url: "/api/user", status: 401, ms: 40, kb: 1 },
      { url: "/img/hero.jpg", status: 200, ms: 900, kb: 640 },
      { url: "/api/orders", status: 500, ms: 300, kb: 2 },
      { url: "/app.js", status: 200, ms: 200, kb: 180 }
    ];
    // summarize(requests) returns { failed: [...urls with status >= 400], slowest: url, totalKb: number }
    console.log(summarize(requests));
   """,
   "instructions": ["Write `summarize(requests)`.", "`slowest` is the URL with the largest `ms`.", "Press **Run Tests**."],
   "sampleInput": "five requests", "expectedOutput": "{failed: [\"/api/user\", \"/api/orders\"], slowest: \"/img/hero.jpg\", totalKb: 837}",
   "hints": ["filter for status >= 400, then map to url.", "reduce to find the request with the largest ms.", "reduce to add up kb."],
   "solution": """
    const requests = [
      { url: "/api/products", status: 200, ms: 120, kb: 14 },
      { url: "/api/user", status: 401, ms: 40, kb: 1 },
      { url: "/img/hero.jpg", status: 200, ms: 900, kb: 640 },
      { url: "/api/orders", status: 500, ms: 300, kb: 2 },
      { url: "/app.js", status: 200, ms: 200, kb: 180 }
    ];
    function summarize(list) {
      return {
        failed: list.filter((r) => r.status >= 400).map((r) => r.url),
        slowest: list.reduce((a, b) => (b.ms > a.ms ? b : a)).url,
        totalKb: list.reduce((s, r) => s + r.kb, 0)
      };
    }
    console.log(summarize(requests));
   """,
   "tests": [{"name": "Prints the summary", "kind": "output", "expect": ["{failed: [\"/api/user\", \"/api/orders\"], slowest: \"/img/hero.jpg\", totalKb: 837}"]}, {"name": "No failures", "kind": "value", "expr": "summarize([{ url: \"/a\", status: 204, ms: 1, kb: 0 }]).failed", "expect": []}]},
  {"type": "C", "slug": "debug-logger", "title": "A switchable debug logger", "objective": "Write logging you can leave in the code safely.",
   "starter": """
    // createLogger(namespace, enabled) returns { debug, warn, error }:
    //  - debug(...args) prints "[namespace] ..." with console.log, but only when enabled is true
    //  - warn(...) uses console.warn and error(...) uses console.error, always, with the same prefix
    //  - every call also returns the formatted message (or null when debug is disabled)
    const cart = createLogger("cart", false);
    const api = createLogger("api", true);
    cart.debug("adding item", 3);
    api.debug("GET /products", 200);
    cart.warn("stock is low");
    api.error("timeout after", 5000, "ms");
   """,
   "instructions": ["Write `createLogger(namespace, enabled)`.", "Join arguments with spaces (use `args.join(\" \")`).", "Press **Run Tests**."],
   "sampleInput": "two loggers", "expectedOutput": "[api] GET /products 200\n[cart] stock is low\n[api] timeout after 5000 ms",
   "hints": ["const fmt = (args) => \"[\" + namespace + \"] \" + args.join(\" \");", "debug: (...args) => { if (!enabled) return null; const m = fmt(args); console.log(m); return m; }", "warn and error always print."],
   "solution": """
    function createLogger(namespace, enabled) {
      const fmt = (args) => "[" + namespace + "] " + args.join(" ");
      return {
        debug(...args) { if (!enabled) return null; const m = fmt(args); console.log(m); return m; },
        warn(...args) { const m = fmt(args); console.warn(m); return m; },
        error(...args) { const m = fmt(args); console.error(m); return m; }
      };
    }
    const cart = createLogger("cart", false);
    const api = createLogger("api", true);
    cart.debug("adding item", 3);
    api.debug("GET /products", 200);
    cart.warn("stock is low");
    api.error("timeout after", 5000, "ms");
   """,
   "tests": [{"name": "Prints enabled and important messages", "kind": "output", "expect": ["[api] GET /products 200", "[cart] stock is low", "[api] timeout after 5000 ms"]}, {"name": "Disabled debug returns null", "kind": "value", "expr": "createLogger(\"x\", false).debug(\"hi\")", "expect": None}]}
 ],
 "prediction": {"code": "console.assert(2 + 2 === 4, \"maths is broken\");\nconsole.log(\"done\");\n", "question": "What is printed?", "options": ["Assertion failed: maths is broken, then done", "done", "Nothing", "An error"], "answer": 1, "explanation": "The condition is true, so console.assert prints nothing."},
 "debugging": "debug-102",
 "scenario": {"title": "\"The save button does nothing\"", "text": "A support ticket says saving fails silently. The developer opens DevTools: the Network panel shows the POST returning 422 with a validation message in the response body, while the page's code only checked for network errors. The fix takes five minutes because the panel showed exactly what the server said.", "code": "const res = { status: 422, body: { error: \"Title is required\" } };\nconsole.log(res.status >= 400 ? \"Show: \" + res.body.error : \"Saved\");\n"},
 "quiz": [
  Q("q-102-1", "Concept", "Which panel shows a request's status and response body?", ["Elements", "Network", "Console", "Application"], 1, ["DOM and CSS.", "Correct.", "Logs.", "Storage."]),
  Q("q-102-2", "Concept", "When does console.assert print?", ["When the condition is true", "When the condition is false", "Always", "Never"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-102-3", "Concept", "What is a long task?", ["A request over 1 MB", "Main-thread work over 50 ms", "A loop", "A timer"], 1, ["No.", "Correct.", "Not necessarily.", "No."]),
  Q("q-102-4", "Identify the bug", "A style change in the Elements panel vanished. Why?", ["DevTools is broken", "Edits in DevTools are not saved to your files", "CSS is cached", "The browser blocked it"], 1, ["No.", "Correct: copy the change into your source.", "No.", "No."]),
  Q("q-102-5", "Predict the output", "What does console.count(\"x\") print the second time?", ["x", "x: 2", "2", "x: 1"], 1, ["It includes the count.", "Correct.", "It includes the label.", "That is the first call."]),
  Q("q-102-6", "Compare two solutions", "Checking how a page behaves on a slow phone connection. Best?", ["Guess", "Network throttling in DevTools", "Use a faster computer", "Disable JavaScript"], 1, ["No.", "Correct.", "Opposite.", "Different test."])
 ],
 "summary": ["DevTools are built into the browser.", "Use the Console's table, group, count and assert.", "Network shows every request with status and body.", "Breakpoints and the Performance panel find logic and speed problems."],
 "relatedProject": "project-49", "next": "lesson-103",
 "prompts": PR("browser developer tools", "Explain the DevTools panels using a car mechanic's diagnostic tools as the analogy.", "Give me five console method calls and ask what each prints.", "A request on my page fails and I cannot see why.", "Create three exercises using console methods and network logs.", "Review my debugging habits and suggest DevTools features I should use.")
}
D102 = {"id": "debug-102", "slug": "logged-reference-later-changed", "lesson": "lesson-102", "level": 5, "category": "DevTools", "title": "The log shows the wrong cart", "env": "worker",
 "problem": "A developer logs a cart snapshot before checkout to compare later, but the saved snapshot already shows the cart after the discount, so the comparison is useless.",
 "reproduce": ["Press **Run Code**.", "Compare the before and after lines.", "Check whether before holds a copy or the same object."],
 "expected": "before: 50, after: 45", "actual": "before: 45, after: 45",
 "broken": """
  const cart = { items: 2, total: 50 };
  const before = cart;
  cart.total = cart.total * 0.9;
  console.log("before: " + before.total + ", after: " + cart.total);
 """,
 "fixed": """
  const cart = { items: 2, total: 50 };
  const before = structuredClone(cart);
  cart.total = cart.total * 0.9;
  console.log("before: " + before.total + ", after: " + cart.total);
 """,
 "hints": ["Is before a copy of the cart?", "It is the same object, so later changes show through it. (A live console can show the same effect when you expand an object you logged earlier.)", "Copy it with structuredClone or JSON.parse(JSON.stringify(...))."],
 "tests": [{"name": "Shows the real before value", "kind": "output", "expect": ["before: 50, after: 45"]}],
 "rootCause": "The snapshot was a reference to the same object, so it reflected later changes. Browser consoles also evaluate logged objects lazily when you expand them, which causes the same confusion.",
 "prevention": ["Log primitive values or copies when you need a snapshot.", "Use structuredClone for deep copies.", "Prefer breakpoints to inspect values at an exact moment."]}

# ------------------------------------------------------------------ Lesson 103
GIT_SIM = """
    // A tiny model of Git: content-addressed commits, each pointing at its parent.
    function hash(text) { let h = 2166136261; for (const c of text) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; } return h.toString(16).padStart(8, "0").slice(0, 7); }
    function createRepo() {
      const commits = new Map();
      let head = null, staged = {}, files = {};
      return {
        write(name, text) { files[name] = text; },
        add(name) { staged[name] = files[name]; },
        commit(message) {
          const parent = head ? commits.get(head) : null;
          const tree = { ...(parent ? parent.tree : {}), ...staged };
          if (parent && JSON.stringify(tree) === JSON.stringify(parent.tree)) return "nothing to commit";
          const id = hash(message + JSON.stringify(tree) + head);
          commits.set(id, { id, message, tree, parent: head });
          head = id; staged = {};
          return id;
        },
        status() {
          const committed = head ? commits.get(head).tree : {};
          return Object.keys(files).sort().map((f) => (f in staged ? "staged:   " : files[f] === committed[f] ? "clean:    " : f in committed ? "modified: " : "untracked:") + " " + f);
        },
        log() { const out = []; for (let id = head; id; id = commits.get(id).parent) out.push(id + " " + commits.get(id).message); return out; },
        show(id) { return commits.get(id); }
      };
    }"""
L103 = {
 "number": 103,
 "openingQuestion": "You changed twenty lines yesterday and today nothing works. How do you get back to the version that worked, and see exactly what changed?",
 "objective": "Use Git's core workflow: the working tree, staging area and commits; status, diff and log; good commit messages; .gitignore; and undoing changes safely.",
 "prerequisites": ["lesson-101"], "estimatedMinutes": 50, "skills": ["git", "version-control"],
 "starter": {"code": "// The everyday Git loop (run these in a terminal in your project folder):\nconst loop = [\n  \"git status            # what changed?\",\n  \"git diff              # show the changed lines\",\n  \"git add cart.js       # stage the change\",\n  \"git commit -m \\\"Fix cart total rounding\\\"\",\n  \"git log --oneline     # history, newest first\"\n];\nloop.forEach((step, i) => console.log(i + 1 + \". \" + step));\n",
  "note": TOOL_NOTE},
 "beginner": [
  "**Git** records snapshots of your project called **commits**. Each commit has a message, an author, a time and a link to the commit before it, so you can always go back.",
  "Files move through three places: the **working tree** (your files), the **staging area** (`git add` chooses what goes into the next commit) and the **repository** (`git commit` saves the snapshot).",
  "`git status` shows what changed, `git diff` shows the exact lines, and `git log` shows the history.",
  "A `.gitignore` file lists things Git should never track, such as `node_modules/`, build output and `.env` files with secrets."
 ],
 "professional": [
  "Each commit is identified by a **hash** of its content and its parent. Changing history changes the hashes, which is why you never rewrite commits others already have.",
  "Make small commits that do one thing, with a message in the imperative mood: a short summary line (about 50 characters), a blank line, then the why. Many teams use Conventional Commits (`fix:`, `feat:`).",
  "Undo safely: `git restore file` discards working changes, `git restore --staged file` unstages, and `git revert <commit>` adds a new commit that undoes an old one without rewriting history.",
  "Stage parts of a file with `git add -p` to keep unrelated changes in separate commits."
 ],
 "definitions": [
  {"term": "Repository", "definition": "A project folder whose history Git tracks, stored in its .git directory."},
  {"term": "Commit", "definition": "A saved snapshot of the staged files with a message and a link to its parent commit."},
  {"term": "Staging area", "definition": "The list of changes that will go into the next commit, filled with git add."},
  {"term": "Working tree", "definition": "The files as they currently are on disk."},
  {"term": ".gitignore", "definition": "A file of patterns for paths Git should not track."}
 ],
 "visual": {"object": "object-081", "title": "Git commit history visualizer", "caption": "Make commits and watch each one link to its parent with a content-based hash."},
 "examples": [
  EX("model", "Working tree, staging and commits", "A tiny model of Git shows why add and commit are separate steps.", GIT_SIM + """
    const repo = createRepo();
    repo.write("cart.js", "total()");
    repo.write("notes.txt", "todo");
    repo.add("cart.js");
    console.log(repo.status());
    repo.commit("Add cart total");
    repo.write("cart.js", "total() // fixed");
    console.log(repo.status());
    console.log(repo.log().length, "commit(s)");
   """, ["[\"staged:    cart.js\", \"untracked: notes.txt\"]", "[\"modified:  cart.js\", \"untracked: notes.txt\"]", "1 commit(s)"], ["Expecting git commit to include changes you never staged with git add."], "Stage and commit the modified cart.js, then print the log.", ["staging area", "git status"], "git", "version control"),
  EX("history", "History is a chain of parents", "Each commit points to the one before it; log walks that chain.", GIT_SIM + """
    const repo = createRepo();
    for (const [file, text, msg] of [["a.js", "1", "Add a"], ["b.js", "2", "Add b"], ["a.js", "1!", "Update a"]]) {
      repo.write(file, text); repo.add(file); repo.commit(msg);
    }
    const log = repo.log();
    console.log(log.map((l) => l.slice(8)));
    const newest = repo.show(log[0].slice(0, 7));
    console.log("parent of newest is", newest.parent === log[1].slice(0, 7) ? "the previous commit" : "?");
    console.log("same content, same commit?", repo.commit("Nothing changed"));
   """, ["[\"Update a\", \"Add b\", \"Add a\"]", "parent of newest is the previous commit", "same content, same commit? nothing to commit"], ["Thinking commits store only differences; Git stores snapshots and computes diffs."], "Print the tree (files) stored in the first commit.", ["git log", "parents", "hashes"], "git", "version control", difficulty="intermediate"),
  EX("diff", "How git diff finds changed lines", "A line-by-line comparison using the longest common subsequence, like diff tools.", """
    function diff(a, b) {
      const A = a.split("\\n"), B = b.split("\\n");
      const L = Array.from({ length: A.length + 1 }, () => Array(B.length + 1).fill(0));
      for (let i = A.length - 1; i >= 0; i--) for (let j = B.length - 1; j >= 0; j--) L[i][j] = A[i] === B[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
      const out = []; let i = 0, j = 0;
      while (i < A.length && j < B.length) {
        if (A[i] === B[j]) { out.push("  " + A[i]); i++; j++; }
        else if (L[i + 1][j] >= L[i][j + 1]) out.push("- " + A[i++]);
        else out.push("+ " + B[j++]);
      }
      while (i < A.length) out.push("- " + A[i++]);
      while (j < B.length) out.push("+ " + B[j++]);
      return out;
    }
    const before = "function total(items) {\\n  let sum = 0;\\n  return sum;\\n}";
    const after = "function total(items) {\\n  let sum = 0;\\n  for (const i of items) sum += i.price;\\n  return sum;\\n}";
    diff(before, after).forEach((line) => console.log(line));
   """, ["  function total(items) {", "    let sum = 0;", "+   for (const i of items) sum += i.price;", "    return sum;", "  }"], ["Committing without reading the diff, and including debug code by accident."], "Change a line instead of adding one and compare the output.", ["git diff", "algorithms"], "git", "code review", difficulty="advanced"),
  EX("gitignore", "What .gitignore keeps out", "Patterns decide which paths Git ignores.", """
    const patterns = ["node_modules/", ".env", "*.log", "dist/", "!important.log"];
    function ignored(path) {
      let result = false;
      for (const p of patterns) {
        const negate = p.startsWith("!");
        const pat = negate ? p.slice(1) : p;
        const re = pat.endsWith("/") ? new RegExp("(^|/)" + pat.slice(0, -1) + "(/|$)") : new RegExp("(^|/)" + pat.replace(/\\./g, "\\\\.").replace(/\\*/g, "[^/]*") + "$");
        if (re.test(path)) result = !negate;
      }
      return result;
    }
    for (const p of ["src/app.js", "node_modules/lodash/index.js", ".env", "logs/error.log", "important.log", "dist/app.min.js", ".env.example"]) {
      console.log((ignored(p) ? "ignored " : "tracked ") + p);
    }
   """, ["tracked src/app.js", "ignored node_modules/lodash/index.js", "ignored .env", "ignored logs/error.log", "tracked important.log", "ignored dist/app.min.js", "tracked .env.example"], ["Committing .env with real secrets before adding it to .gitignore."], "Add a pattern that ignores every .DS_Store file.", [".gitignore", "patterns"], "git", "project setup", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "forgot-to-stage", "title": "The fix is not in the commit", "objective": "Stage changes before committing.",
   "starter": GIT_SIM + """
    const repo = createRepo();
    repo.write("cart.js", "v1"); repo.add("cart.js"); repo.commit("Add cart");
    repo.write("cart.js", "v2 (fixed)");
    const result = repo.commit("Fix cart rounding");
    console.log(result === "nothing to commit" ? "nothing to commit" : "committed");
    console.log(repo.status());
   """,
   "prediction": {"question": "What does the starter print first?", "options": ["committed", "nothing to commit", "An error", "Fix cart rounding"], "answer": 1, "explanation": "The change was written but never staged, so the commit has nothing new."},
   "instructions": ["Predict, then run.", "Stage cart.js before committing so the output is `committed` and the status shows it clean.", "Press **Run Tests**."],
   "sampleInput": "one change", "expectedOutput": "committed\n[\"clean:     cart.js\"]",
   "hints": ["Which step is missing between write and commit?", "git add.", "repo.add(\"cart.js\"); before the commit."],
   "solution": GIT_SIM + """
    const repo = createRepo();
    repo.write("cart.js", "v1"); repo.add("cart.js"); repo.commit("Add cart");
    repo.write("cart.js", "v2 (fixed)");
    repo.add("cart.js");
    const result = repo.commit("Fix cart rounding");
    console.log(result === "nothing to commit" ? "nothing to commit" : "committed");
    console.log(repo.status());
   """,
   "tests": [{"name": "The fix is committed", "kind": "output", "expect": ["committed", "[\"clean:     cart.js\"]"]}]},
  {"type": "B", "slug": "commit-message-check", "title": "Check commit messages", "objective": "Enforce a commit message convention.",
   "starter": """
    // checkMessage(msg) returns an array of problems (empty when fine):
    //  - "subject too long" when the first line is over 50 characters
    //  - "use the imperative mood" when the subject starts with "Added", "Fixed" or "Updated"
    //  - "missing blank line" when there is a second line that is not empty
    //  - "ends with a period" when the subject ends with "."
    const msgs = ["Fix cart rounding", "Fixed the bug.", "Add product search to the catalogue page with filters and paging", "Add tests\\nCovers empty carts"];
    for (const m of msgs) console.log(JSON.stringify(m.split("\\n")[0]) + ": " + (checkMessage(m).join(", ") || "ok"));
   """,
   "instructions": ["Write `checkMessage(msg)`.", "Report problems in the order listed.", "Press **Run Tests**."],
   "sampleInput": "four messages", "expectedOutput": "\"Fix cart rounding\": ok\n\"Fixed the bug.\": use the imperative mood, ends with a period\n\"Add product search to the catalogue page with filters and paging\": subject too long\n\"Add tests\": missing blank line",
   "hints": ["const [subject, second] = msg.split(\"\\n\");", "/^(Added|Fixed|Updated)\\b/.test(subject)", "second !== undefined && second !== \"\""],
   "solution": """
    function checkMessage(msg) {
      const [subject, second] = msg.split("\\n");
      const problems = [];
      if (subject.length > 50) problems.push("subject too long");
      if (/^(Added|Fixed|Updated)\\b/.test(subject)) problems.push("use the imperative mood");
      if (second !== undefined && second !== "") problems.push("missing blank line");
      if (subject.endsWith(".")) problems.push("ends with a period");
      return problems;
    }
    const msgs = ["Fix cart rounding", "Fixed the bug.", "Add product search to the catalogue page with filters and paging", "Add tests\\nCovers empty carts"];
    for (const m of msgs) console.log(JSON.stringify(m.split("\\n")[0]) + ": " + (checkMessage(m).join(", ") || "ok"));
   """,
   "tests": [{"name": "Checks every message", "kind": "output", "expect": ["\"Fix cart rounding\": ok", "\"Fixed the bug.\": use the imperative mood, ends with a period", "\"Add product search to the catalogue page with filters and paging\": subject too long", "\"Add tests\": missing blank line"]}, {"name": "Body after a blank line is fine", "kind": "value", "expr": "checkMessage(\"Add tests\\n\\nCovers empty carts\")", "expect": []}]},
  {"type": "C", "slug": "status-report", "title": "Compute git status", "objective": "Compare three snapshots the way git status does.",
   "starter": """
    // status(head, index, work) compares three snapshots ({ file: content }):
    //   head = last commit, index = staging area, work = files on disk.
    // Return lines, sorted by file name, for every file that is not clean:
    //   "new file:   x"   in index but not in head
    //   "staged:     x"   in index with different content from head
    //   "modified:   x"   work differs from index (only if the file is in index)
    //   "deleted:    x"   in index but missing from work
    //   "untracked:  x"   in work but not in index
    // A file can produce two lines (staged and then modified).
    const head = { "a.js": "1", "b.js": "2", "c.js": "3" };
    const index = { "a.js": "1", "b.js": "2b", "c.js": "3", "d.js": "4" };
    const work = { "a.js": "1x", "b.js": "2b", "d.js": "4", "e.js": "5" };
    status(head, index, work).forEach((l) => console.log(l));
   """,
   "instructions": ["Write `status(head, index, work)`.", "Check each file in the sorted union of all names, applying the rules in the order listed.", "Press **Run Tests**."],
   "sampleInput": "three snapshots", "expectedOutput": "modified:   a.js\nstaged:     b.js\ndeleted:    c.js\nnew file:   d.js\nuntracked:  e.js",
   "hints": ["const names = [...new Set([...Object.keys(head), ...Object.keys(index), ...Object.keys(work)])].sort();", "Staged-side checks compare index with head; working-side checks compare work with index.", "Use `in` to test whether a file exists in a snapshot."],
   "solution": """
    function status(head, index, work) {
      const names = [...new Set([...Object.keys(head), ...Object.keys(index), ...Object.keys(work)])].sort();
      const out = [];
      for (const f of names) {
        if (f in index && !(f in head)) out.push("new file:   " + f);
        else if (f in index && index[f] !== head[f]) out.push("staged:     " + f);
        if (f in index && f in work && work[f] !== index[f]) out.push("modified:   " + f);
        if (f in index && !(f in work)) out.push("deleted:    " + f);
        if (f in work && !(f in index)) out.push("untracked:  " + f);
      }
      return out;
    }
    const head = { "a.js": "1", "b.js": "2", "c.js": "3" };
    const index = { "a.js": "1", "b.js": "2b", "c.js": "3", "d.js": "4" };
    const work = { "a.js": "1x", "b.js": "2b", "d.js": "4", "e.js": "5" };
    status(head, index, work).forEach((l) => console.log(l));
   """,
   "tests": [{"name": "Prints the status", "kind": "output", "expect": ["modified:   a.js", "staged:     b.js", "deleted:    c.js", "new file:   d.js", "untracked:  e.js"]}, {"name": "Staged and modified", "kind": "value", "expr": "status({ x: \"1\" }, { x: \"2\" }, { x: \"3\" })", "expect": ["staged:     x", "modified:   x"]}, {"name": "Clean tree", "kind": "value", "expr": "status({ x: \"1\" }, { x: \"1\" }, { x: \"1\" })", "expect": []}]}
 ],
 "prediction": {"code": "// You edit app.js, run git add app.js, then edit app.js again.\n// Then you run: git commit -m \"Update app\"\n", "question": "Which version of app.js is committed?", "options": ["The latest edit", "The version you staged with git add", "Both", "Neither"], "answer": 1, "explanation": "A commit takes the staging area. The second edit stays as a modified working-tree change until you add it."},
 "debugging": "debug-103",
 "scenario": {"title": "Finding when a bug appeared", "text": "A discount stopped applying sometime last week. Because the team makes small, well-described commits, a developer reads git log, runs git diff between the last good and first bad commits, and finds the one-line change in five minutes. git revert undoes it with a new commit that everyone can pull.", "code": "const log = [\"a1f3c9e Apply discount before tax\", \"7be20d1 Rename discount variable\", \"c0ffee1 Add discount codes\"];\nconsole.log(log.find((l) => l.includes(\"before tax\")));\n"},
 "quiz": [
  Q("q-103-1", "Concept", "What does git add do?", ["Creates a commit", "Stages changes for the next commit", "Uploads to GitHub", "Deletes files"], 1, ["That is commit.", "Correct.", "That is push.", "No."]),
  Q("q-103-2", "Concept", "What does a commit link to?", ["Its child", "Its parent commit", "Every file on disk", "The remote"], 1, ["Children are not stored.", "Correct.", "Only the staged snapshot.", "No."]),
  Q("q-103-3", "Concept", "Which file should be in .gitignore?", ["package.json", "README.md", ".env with API keys", "src/app.js"], 2, ["Commit it.", "Commit it.", "Correct.", "Commit it."]),
  Q("q-103-4", "Identify the bug", "Why does the commit say nothing to commit?", ["The message is too short", "The changes were never staged", "Git is broken", "The file is ignored by mistake... always"], 1, ["No.", "Correct.", "No.", "Possible but less likely; check git status."], "git commit -m \"Fix totals\""),
  Q("q-103-5", "Concept", "Safest way to undo a commit others already pulled?", ["Delete the .git folder", "git revert", "Rewrite history with a force push", "Edit the file and lie in the message"], 1, ["Destroys history.", "Correct: a new commit that undoes it.", "Breaks teammates' copies.", "No."]),
  Q("q-103-6", "Compare two solutions", "Which commit message is better?", ["stuff", "Fix rounding in cart total for 3-decimal prices", "Fixed it.", "WIP"], 1, ["Says nothing.", "Correct: specific and imperative.", "Vague.", "Vague."])
 ],
 "summary": ["Git stores snapshots called commits, each linked to its parent.", "git add stages; git commit saves the staged snapshot.", "status, diff and log show what changed and when.", "Ignore secrets and generated files; undo with restore and revert."],
 "relatedProject": "project-41", "next": "lesson-104",
 "prompts": PR("Git fundamentals", "Explain the working tree, staging area and commits using packing boxes for a move as the analogy.", "Give me five git command sequences and ask what git status shows after each.", "Git says nothing to commit but I changed a file.", "Create three exercises on staging, commit messages and .gitignore.", "Review my last five commit messages and suggest better ones.")
}
D103 = {"id": "debug-103", "slug": "gitignore-after-commit", "lesson": "lesson-103", "level": 5, "category": "Git", "title": "The secret file is still tracked", "env": "worker",
 "problem": "A developer added .env to .gitignore, but the check still says the secrets file is tracked. The checker models Git's rule: ignore patterns only apply to untracked files.",
 "reproduce": ["Press **Run Code**.", "Look at which files are already tracked.", "Check what the cleanup step does."],
 "expected": ".env tracked: false", "actual": ".env tracked: true",
 "broken": """
  const tracked = new Set(["app.js", ".env"]);
  const gitignore = [".env"];
  function trackedAfterCleanup() {
    // .gitignore only stops NEW files from being added
    return tracked.has(".env");
  }
  console.log(".env tracked: " + trackedAfterCleanup());
 """,
 "fixed": """
  const tracked = new Set(["app.js", ".env"]);
  const gitignore = [".env"];
  function trackedAfterCleanup() {
    // git rm --cached .env : stop tracking it but keep the file on disk
    for (const pattern of gitignore) tracked.delete(pattern);
    return tracked.has(".env");
  }
  console.log(".env tracked: " + trackedAfterCleanup());
 """,
 "hints": ["Does .gitignore affect files Git already tracks?", "No. You must stop tracking them explicitly.", "Model git rm --cached: remove ignored names from the tracked set."],
 "tests": [{"name": "The secret file is no longer tracked", "kind": "output", "expect": [".env tracked: false"]}],
 "rootCause": ".gitignore only affects untracked files. A file committed earlier stays tracked until it is removed from the index with git rm --cached.",
 "prevention": ["Create .gitignore before the first commit.", "Run git rm --cached on files that were committed by mistake.", "Rotate any secret that was ever committed: it remains in history."]}

# ------------------------------------------------------------------ Lesson 104
L104 = {
 "number": 104,
 "openingQuestion": "Five developers change the same project every day. How do they work at the same time without overwriting each other, and how does a change get reviewed before it ships?",
 "objective": "Collaborate with Git and GitHub: remotes, branches, pull requests, code review, merging and resolving conflicts, and protecting the main branch.",
 "prerequisites": ["lesson-103"], "estimatedMinutes": 50, "skills": ["git", "collaboration"],
 "starter": {"code": "const flow = [\n  \"git switch -c fix-cart-total     # new branch from main\",\n  \"(edit, add, commit)\",\n  \"git push -u origin fix-cart-total # publish the branch\",\n  \"Open a pull request on GitHub\",\n  \"Review, checks pass, merge into main\",\n  \"git switch main && git pull      # get the merged result\"\n];\nflow.forEach((s) => console.log(\"- \" + s));\n",
  "note": TOOL_NOTE},
 "beginner": [
  "**GitHub** hosts Git repositories online. The online copy is called a **remote**, usually named `origin`. `git push` sends your commits up; `git pull` brings others' commits down.",
  "A **branch** is a movable name for a line of commits. Work on a new branch for each change so `main` always stays working.",
  "A **pull request** (PR) asks to merge your branch into `main`. Teammates **review** the changes, comment, and approve; automated **checks** (tests, linting) run too.",
  "A **merge conflict** happens when two branches change the same lines. Git marks them with `<<<<<<<`, `=======` and `>>>>>>>`; you choose the right result and commit."
 ],
 "professional": [
  "A **fast-forward** merge just moves `main` forward when nothing else changed; otherwise Git creates a **merge commit** with two parents. Squash merging combines a PR into one commit.",
  "Protect `main` with branch rules: require pull requests, passing checks and at least one approval, so nobody pushes untested code directly.",
  "Keep PRs small and focused, with a clear description (what, why, how to test). Reviewers find more problems in 200 lines than in 2,000.",
  "In review, comment on behaviour, correctness, tests and readability; be specific and kind. As the author, respond to every comment and do not take it personally."
 ],
 "definitions": [
  {"term": "Remote", "definition": "Another copy of the repository, such as the one on GitHub, usually called origin."},
  {"term": "Branch", "definition": "A named pointer to a line of commits that moves forward as you commit."},
  {"term": "Pull request", "definition": "A request to merge a branch, with discussion, review and automated checks."},
  {"term": "Merge conflict", "definition": "A situation where two branches changed the same lines and Git needs a person to decide."},
  {"term": "Fast-forward", "definition": "A merge that only moves the branch pointer because no other commits were added."}
 ],
 "visual": {"object": "object-082", "title": "Git branch and merge laboratory", "caption": "Create branches, commit on each, and see when a merge fast-forwards, creates a merge commit or conflicts."},
 "examples": [
  EX("branches", "Branches are pointers", "Creating a branch is cheap: it is just a name pointing at a commit.", """
    const commits = { c1: { parent: null, msg: "Initial" }, c2: { parent: "c1", msg: "Add cart" } };
    const branches = { main: "c2" };
    let next = 3;
    const commitOn = (branch, msg) => { const id = "c" + next++; commits[id] = { parent: branches[branch], msg }; branches[branch] = id; };
    branches["fix-total"] = branches.main;
    commitOn("fix-total", "Fix total rounding");
    commitOn("main", "Update README");
    const history = (b) => { const out = []; for (let id = branches[b]; id; id = commits[id].parent) out.push(commits[id].msg); return out.join(" <- "); };
    console.log("main:      " + history("main"));
    console.log("fix-total: " + history("fix-total"));
   """, ["main:      Update README <- Add cart <- Initial", "fix-total: Fix total rounding <- Add cart <- Initial"], ["Working directly on main, so unfinished work blocks everyone else."], "Create a third branch from fix-total and commit on it.", ["branches", "pointers"], "git", "team workflow"),
  EX("merge-kinds", "Fast-forward or merge commit?", "If main has not moved, merging just moves the pointer.", """
    function mergeKind(mainHistory, branchHistory) {
      const base = mainHistory[0];
      if (branchHistory.includes(base)) return "fast-forward: main moves to " + branchHistory[0];
      const common = mainHistory.find((c) => branchHistory.includes(c));
      return "merge commit with parents " + mainHistory[0] + " and " + branchHistory[0] + " (common ancestor " + common + ")";
    }
    console.log(mergeKind(["c2", "c1"], ["c4", "c3", "c2", "c1"]));
    console.log(mergeKind(["c5", "c2", "c1"], ["c4", "c3", "c2", "c1"]));
   """, ["fast-forward: main moves to c4", "merge commit with parents c5 and c4 (common ancestor c2)"], ["Being surprised by merge commits when main moved on while you worked."], "Add a case where the branch has no new commits.", ["merge", "fast-forward"], "git", "team workflow", difficulty="intermediate"),
  EX("conflict", "Where conflicts come from", "A three-way merge compares both sides with their common ancestor, line by line.", """
    function merge3(base, ours, theirs) {
      const out = [];
      for (let i = 0; i < base.length; i++) {
        const b = base[i], o = ours[i], t = theirs[i];
        if (o === t) out.push(o);
        else if (o === b) out.push(t);
        else if (t === b) out.push(o);
        else out.push("<<<<<<< ours", o, "=======", t, ">>>>>>> theirs");
      }
      return out;
    }
    const base = ["const TAX = 0.13;", "const SHIPPING = 5;", "const CURRENCY = 'CAD';"];
    const ours = ["const TAX = 0.15;", "const SHIPPING = 5;", "const CURRENCY = 'CAD';"];
    const theirs = ["const TAX = 0.13;", "const SHIPPING = 7;", "const CURRENCY = 'USD';"];
    merge3(base, ours, theirs).forEach((l) => console.log(l));
    console.log("---");
    merge3(base, ours, ["const TAX = 0.12;", ...base.slice(1)]).forEach((l) => console.log(l));
   """, ["const TAX = 0.15;", "const SHIPPING = 7;", "const CURRENCY = 'USD';", "---", "<<<<<<< ours", "const TAX = 0.15;", "=======", "const TAX = 0.12;", ">>>>>>> theirs", "const SHIPPING = 5;", "const CURRENCY = 'CAD';"], ["Resolving a conflict by deleting the markers and keeping both lines."], "Make both sides change SHIPPING to the same value.", ["three-way merge", "conflicts"], "git", "team workflow", difficulty="advanced"),
  EX("codeowners", "Who reviews what", "A CODEOWNERS file assigns reviewers by path; the last matching rule wins.", """
    const rules = [["*", "@team-leads"], ["/web/", "@frontend"], ["*.test.js", "@qa"], ["/web/payments/", "@payments"]];
    function owners(path) {
      let match = null;
      for (const [pattern, who] of rules) {
        const ok = pattern === "*" || (pattern.startsWith("/") && pattern.endsWith("/") ? ("/" + path).startsWith(pattern) : pattern.startsWith("*") ? path.endsWith(pattern.slice(1)) : path === pattern);
        if (ok) match = who;
      }
      return match;
    }
    for (const p of ["README.md", "web/cart.js", "web/cart.test.js", "web/payments/card.js"]) console.log(p.padEnd(22) + owners(p));
   """, ["README.md             @team-leads", "web/cart.js           @frontend", "web/cart.test.js      @qa", "web/payments/card.js  @payments"], ["Writing broad rules after specific ones, so the broad rule wins."], "Add a rule for docs/ owned by @writers.", ["CODEOWNERS", "code review"], "github", "team workflow", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "conflict-markers-left", "title": "The merged file still has conflict markers", "objective": "Resolve a conflict completely.",
   "starter": """
    const merged = [
      "const TAX = 0.13;",
      "<<<<<<< ours",
      "const SHIPPING = 5;",
      "=======",
      "const SHIPPING = 7;",
      ">>>>>>> theirs",
      "const CURRENCY = 'CAD';"
    ];
    // The team agreed on SHIPPING = 7. Resolve the conflict in `resolved`.
    const resolved = merged.filter((line) => line !== "const SHIPPING = 5;");
    const hasMarkers = resolved.some((l) => /^(<<<<<<<|=======|>>>>>>>)/.test(l));
    console.log(hasMarkers ? "still conflicted" : resolved.join(" "));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["The resolved code", "still conflicted", "An error", "Nothing"], "answer": 1, "explanation": "It removed the losing line but left the three marker lines in the file."},
   "instructions": ["Predict, then run.", "Remove the marker lines as well, keeping SHIPPING = 7.", "Press **Run Tests**."],
   "sampleInput": "a conflicted file", "expectedOutput": "const TAX = 0.13; const SHIPPING = 7; const CURRENCY = 'CAD';",
   "hints": ["What else must go besides the losing line?", "Every <<<<<<<, ======= and >>>>>>> line.", "Filter out lines matching the marker pattern too."],
   "solution": """
    const merged = [
      "const TAX = 0.13;",
      "<<<<<<< ours",
      "const SHIPPING = 5;",
      "=======",
      "const SHIPPING = 7;",
      ">>>>>>> theirs",
      "const CURRENCY = 'CAD';"
    ];
    const resolved = merged.filter((line) => line !== "const SHIPPING = 5;" && !/^(<<<<<<<|=======|>>>>>>>)/.test(line));
    const hasMarkers = resolved.some((l) => /^(<<<<<<<|=======|>>>>>>>)/.test(l));
    console.log(hasMarkers ? "still conflicted" : resolved.join(" "));
   """,
   "tests": [{"name": "Fully resolved", "kind": "output", "expect": ["const TAX = 0.13; const SHIPPING = 7; const CURRENCY = 'CAD';"]}]},
  {"type": "B", "slug": "pr-checklist", "title": "A pull request checklist", "objective": "Automate a pull request review checklist.",
   "starter": """
    // reviewPR(pr) returns a list of blocking problems:
    //  - "title must start with feat:, fix:, docs: or test:"
    //  - "description is empty" (blank after trimming)
    //  - "too large: N lines" when additions + deletions is over 400
    //  - "checks failing" when any check is not "pass"
    //  - "needs an approval" when approvals is 0
    const prs = [
      { title: "fix: round cart totals", body: "Rounds to cents.", additions: 30, deletions: 4, checks: ["pass", "pass"], approvals: 1 },
      { title: "Update stuff", body: "  ", additions: 380, deletions: 90, checks: ["pass", "fail"], approvals: 0 }
    ];
    for (const pr of prs) console.log(pr.title + " -> " + (reviewPR(pr).join("; ") || "ready to merge"));
   """,
   "instructions": ["Write `reviewPR(pr)`.", "Report problems in the order listed.", "Press **Run Tests**."],
   "sampleInput": "two pull requests", "expectedOutput": "fix: round cart totals -> ready to merge\nUpdate stuff -> title must start with feat:, fix:, docs: or test:; description is empty; too large: 470 lines; checks failing; needs an approval",
   "hints": ["/^(feat|fix|docs|test):/.test(pr.title)", "const size = pr.additions + pr.deletions;", "pr.checks.some((c) => c !== \"pass\")"],
   "solution": """
    function reviewPR(pr) {
      const problems = [];
      if (!/^(feat|fix|docs|test):/.test(pr.title)) problems.push("title must start with feat:, fix:, docs: or test:");
      if (!pr.body.trim()) problems.push("description is empty");
      const size = pr.additions + pr.deletions;
      if (size > 400) problems.push("too large: " + size + " lines");
      if (pr.checks.some((c) => c !== "pass")) problems.push("checks failing");
      if (pr.approvals === 0) problems.push("needs an approval");
      return problems;
    }
    const prs = [
      { title: "fix: round cart totals", body: "Rounds to cents.", additions: 30, deletions: 4, checks: ["pass", "pass"], approvals: 1 },
      { title: "Update stuff", body: "  ", additions: 380, deletions: 90, checks: ["pass", "fail"], approvals: 0 }
    ];
    for (const pr of prs) console.log(pr.title + " -> " + (reviewPR(pr).join("; ") || "ready to merge"));
   """,
   "tests": [{"name": "Reviews both", "kind": "output", "expect": ["fix: round cart totals -> ready to merge", "Update stuff -> title must start with feat:, fix:, docs: or test:; description is empty; too large: 470 lines; checks failing; needs an approval"]}, {"name": "Exactly 400 lines is fine", "kind": "value", "expr": "reviewPR({ title: \"docs: x\", body: \"y\", additions: 400, deletions: 0, checks: [], approvals: 2 })", "expect": []}]},
  {"type": "C", "slug": "three-way-merge", "title": "A three-way merge", "objective": "Merge two versions of a config file with a common ancestor.",
   "starter": """
    // merge(base, ours, theirs) merges three objects of settings (same keys or added keys):
    //  - a key changed only on one side takes that side's value
    //  - a key changed the same way on both sides takes that value
    //  - a key changed differently on both sides is a conflict
    //  - a key added on only one side is kept
    // Return { result, conflicts } where conflicts lists the conflicting keys, sorted; conflicting keys keep the base value.
    const base = { theme: "light", pageSize: 20, lang: "en" };
    const ours = { theme: "dark", pageSize: 20, lang: "fr", beta: true };
    const theirs = { theme: "light", pageSize: 50, lang: "de" };
    console.log(merge(base, ours, theirs));
   """,
   "instructions": ["Write `merge(base, ours, theirs)`.", "Visit keys in the order they first appear in base, then ours, then theirs.", "Press **Run Tests**."],
   "sampleInput": "three versions", "expectedOutput": "{result: {theme: \"dark\", pageSize: 50, lang: \"en\", beta: true}, conflicts: [\"lang\"]}",
   "hints": ["const keys = [...new Set([...Object.keys(base), ...Object.keys(ours), ...Object.keys(theirs)])];", "if (o === t) take o; else if (o === b) take t; else if (t === b) take o; else conflict.", "Missing keys are undefined, so the same rules handle added keys."],
   "solution": """
    function merge(base, ours, theirs) {
      const keys = [...new Set([...Object.keys(base), ...Object.keys(ours), ...Object.keys(theirs)])];
      const result = {}, conflicts = [];
      for (const k of keys) {
        const b = base[k], o = ours[k], t = theirs[k];
        let v;
        if (o === t) v = o;
        else if (o === b) v = t;
        else if (t === b) v = o;
        else { conflicts.push(k); v = b; }
        if (v !== undefined) result[k] = v;
      }
      return { result, conflicts: conflicts.sort() };
    }
    const base = { theme: "light", pageSize: 20, lang: "en" };
    const ours = { theme: "dark", pageSize: 20, lang: "fr", beta: true };
    const theirs = { theme: "light", pageSize: 50, lang: "de" };
    console.log(merge(base, ours, theirs));
   """,
   "tests": [{"name": "Merges and reports conflicts", "kind": "output", "expect": ["{result: {theme: \"dark\", pageSize: 50, lang: \"en\", beta: true}, conflicts: [\"lang\"]}"]}, {"name": "Same change on both sides", "kind": "value", "expr": "merge({ a: 1 }, { a: 2 }, { a: 2 })", "expect": {"result": {"a": 2}, "conflicts": []}}]}
 ],
 "prediction": {"code": "// main: c1 <- c2\n// feature branch made from c2: c2 <- c3 <- c4\n// Nobody committed to main since. You merge feature into main.\n", "question": "What kind of merge happens?", "options": ["A merge commit", "A fast-forward", "A conflict", "Nothing"], "answer": 1, "explanation": "main has not moved, so Git just moves the main pointer to c4."},
 "debugging": "debug-104",
 "scenario": {"title": "A safer release process", "text": "After a broken change was pushed straight to main and took the site down, the team turned on branch protection: every change now goes through a pull request with passing tests and one approval. Releases became boring, which is exactly what everyone wanted.", "code": "const rules = { requirePR: true, requiredChecks: [\"test\", \"lint\"], approvals: 1 };\nconsole.log(Object.keys(rules).join(\", \"));\n"},
 "quiz": [
  Q("q-104-1", "Concept", "What does git push do?", ["Downloads commits", "Sends your commits to the remote", "Creates a branch", "Merges a PR"], 1, ["That is pull.", "Correct.", "No.", "No."]),
  Q("q-104-2", "Concept", "Why use a branch per change?", ["Branches are faster", "main stays working while changes are reviewed", "GitHub requires it", "To avoid commits"], 1, ["No.", "Correct.", "Not required.", "No."]),
  Q("q-104-3", "Concept", "When does a merge conflict happen?", ["Always", "When both branches changed the same lines differently", "When files are large", "When a branch is old"], 1, ["No.", "Correct.", "No.", "Not by itself."]),
  Q("q-104-4", "Identify the bug", "Why does the build fail after resolving a conflict?", ["The markers were left in the file", "Git is broken", "The branch is too long", "The PR has no title"], 0, ["Correct.", "No.", "No.", "No."], "<<<<<<< ours\nconst limit = 5;\n=======\nconst limit = 10;\n>>>>>>> theirs"),
  Q("q-104-5", "Concept", "What does branch protection on main do?", ["Hides main", "Requires PRs, checks or approvals before changes land", "Deletes old branches", "Encrypts the code"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-104-6", "Compare two solutions", "Which PR is easier to review well?", ["2,000 lines touching ten features", "150 lines fixing one bug with a test", "They are equal", "Neither"], 1, ["Reviewers miss problems.", "Correct.", "No.", "No."])
 ],
 "summary": ["Remotes, push and pull share commits.", "Branches keep work separate; pull requests bring it back with review.", "Conflicts are resolved by choosing the right lines and removing markers.", "Protect main and keep pull requests small."],
 "relatedProject": "project-50", "next": "lesson-105",
 "prompts": PR("Git branches and GitHub pull requests", "Explain branches, pull requests and merge conflicts using editing a shared document as the analogy.", "Give me five branch and merge situations and ask what Git does.", "I have a merge conflict and I am not sure which lines to keep.", "Create three exercises on branches, merges and pull request reviews.", "Review my pull request description and suggest what reviewers need to know.")
}
D104 = {"id": "debug-104", "slug": "codeowners-order", "lesson": "lesson-104", "level": 5, "category": "GitHub", "title": "Payments changes skip the payments team", "env": "worker",
 "problem": "Changes to payment files should be reviewed by @payments, but the owners check assigns @frontend.",
 "reproduce": ["Press **Run Code**.", "Find the rules that match web/payments/card.js.", "Remember that the last matching rule wins."],
 "expected": "web/payments/card.js -> @payments", "actual": "web/payments/card.js -> @frontend",
 "broken": """
  const rules = [["/web/payments/", "@payments"], ["/web/", "@frontend"]];
  function owner(path) {
    let who = null;
    for (const [prefix, team] of rules) if (("/" + path).startsWith(prefix)) who = team;
    return who;
  }
  console.log("web/payments/card.js -> " + owner("web/payments/card.js"));
 """,
 "fixed": """
  const rules = [["/web/", "@frontend"], ["/web/payments/", "@payments"]];
  function owner(path) {
    let who = null;
    for (const [prefix, team] of rules) if (("/" + path).startsWith(prefix)) who = team;
    return who;
  }
  console.log("web/payments/card.js -> " + owner("web/payments/card.js"));
 """,
 "hints": ["How many rules match the path?", "Both do, and the later rule wins.", "Put the more specific rule after the general one."],
 "tests": [{"name": "Payments owns payment files", "kind": "output", "expect": ["web/payments/card.js -> @payments"]}],
 "rootCause": "In CODEOWNERS the last matching pattern takes precedence. The general /web/ rule came after the specific payments rule and overrode it.",
 "prevention": ["Order rules from general to specific.", "Test ownership for a few sample paths.", "Review CODEOWNERS changes like code."]}

# ------------------------------------------------------------------ Lesson 105
L105 = {
 "number": 105,
 "openingQuestion": "You clone a project and type npm install, then npm run dev. What did those commands read, and how do you set up a new project the same way?",
 "objective": "Set up and run JavaScript projects with npm: npm init, scripts and pre/post hooks, npx, the module type and entry points, the engines field and a clean project layout.",
 "prerequisites": ["lesson-093", "lesson-103"], "estimatedMinutes": 45, "skills": ["npm", "tooling"],
 "starter": {"code": "const pkg = {\n  name: \"task-cli\",\n  version: \"0.1.0\",\n  type: \"module\",\n  bin: { tasks: \"./bin/tasks.js\" },\n  scripts: { start: \"node src/index.js\", test: \"node --test\", lint: \"eslint .\" },\n  engines: { node: \">=20\" }\n};\nfor (const [name, cmd] of Object.entries(pkg.scripts)) console.log(\"npm run \" + name.padEnd(6) + \"-> \" + cmd);\n",
  "note": TOOL_NOTE},
 "beginner": [
  "`npm init -y` creates a `package.json` for a new project. It describes the project and is where npm records dependencies and **scripts**.",
  "**Scripts** are named commands: `npm run lint` runs the `lint` script. `npm start` and `npm test` are shortcuts for the `start` and `test` scripts.",
  "`npm install some-package` adds a runtime dependency; `npm install -D some-tool` adds a development dependency. `npx some-tool` runs a tool without installing it globally.",
  "Scripts can use tools installed in the project because npm adds `node_modules/.bin` to the path while a script runs."
 ],
 "professional": [
  "`\"type\": \"module\"` makes `.js` files ES modules (`import`/`export`); without it they are CommonJS (`require`). `.mjs` is always ESM and `.cjs` always CommonJS.",
  "`main` (or the newer `exports` map) says what `import \"your-package\"` loads; `bin` installs command-line programs; `files` limits what is published.",
  "`pre` and `post` scripts run automatically around a script (`pretest`, `test`, `posttest`). Use them sparingly; explicit scripts like `\"check\": \"npm run lint && npm test\"` are clearer.",
  "Pin the Node version with `engines` (and often an `.nvmrc`), keep scripts cross-platform (avoid shell-only syntax), and use `npm ci` in automated builds."
 ],
 "definitions": [
  {"term": "npm script", "definition": "A named command in package.json run with npm run <name>."},
  {"term": "npx", "definition": "Runs a package's command, from the project or downloaded temporarily."},
  {"term": "\"type\": \"module\"", "definition": "A package.json setting that makes .js files ES modules."},
  {"term": "bin", "definition": "A package.json field that maps command names to script files."},
  {"term": "engines", "definition": "A package.json field declaring which Node.js versions the project supports."}
 ],
 "visual": {"object": "object-083", "title": "npm dependency graph", "caption": "Explore how a project's scripts, dependencies and their own dependencies fit together."},
 "examples": [
  EX("scripts-order", "pre and post scripts", "npm runs pre<name>, then <name>, then post<name> when they exist.", """
    const scripts = { pretest: "eslint .", test: "node --test", posttest: "echo done", build: "vite build", prebuild: "rm -rf dist" };
    function plan(name) {
      if (!scripts[name]) throw new Error("Missing script: \\"" + name + "\\"");
      return ["pre" + name, name, "post" + name].filter((s) => s in scripts).map((s) => s + ": " + scripts[s]);
    }
    console.log(plan("test"));
    console.log(plan("build"));
    try { plan("deploy"); } catch (e) { console.log("npm error " + e.message); }
   """, ["[\"pretest: eslint .\", \"test: node --test\", \"posttest: echo done\"]", "[\"prebuild: rm -rf dist\", \"build: vite build\"]", "npm error Missing script: \"deploy\""], ["Forgetting that pre/post scripts run, and wondering why a test command also lints."], "Add a postbuild script that copies a file.", ["npm scripts", "lifecycle"], "npm", "build pipeline"),
  EX("module-type", "ESM or CommonJS?", "The file extension and the package's type decide how Node treats a file.", """
    function moduleKind(file, pkgType) {
      if (file.endsWith(".mjs")) return "ES module";
      if (file.endsWith(".cjs")) return "CommonJS";
      if (file.endsWith(".js")) return pkgType === "module" ? "ES module" : "CommonJS";
      return "not JavaScript";
    }
    for (const [file, type] of [["index.js", "module"], ["index.js", undefined], ["config.cjs", "module"], ["tool.mjs", undefined]]) {
      console.log(file.padEnd(11) + ("type=" + (type || "(none)")).padEnd(13) + moduleKind(file, type));
    }
   """, ["index.js   type=module  ES module", "index.js   type=(none)  CommonJS", "config.cjs type=module  CommonJS", "tool.mjs   type=(none)  ES module"], ["Using import in a .js file without \"type\": \"module\", which fails with a syntax error in Node."], "Add a .json file and decide what to print.", ["ESM", "CommonJS", "type"], "npm", "project setup", difficulty="intermediate"),
  EX("engines", "Checking the engines field", "A simple check that the current Node version satisfies \">=20\".", """
    function satisfiesMin(version, range) {
      const want = range.replace(">=", "").split(".").map(Number);
      const have = version.replace(/^v/, "").split(".").map(Number);
      for (let i = 0; i < 3; i++) { const a = have[i] || 0, b = want[i] || 0; if (a !== b) return a > b; }
      return true;
    }
    const engines = { node: ">=20.11" };
    for (const v of ["v18.19.0", "v20.11.0", "v20.9.0", "v22.3.1"]) console.log(v.padEnd(9) + (satisfiesMin(v, engines.node) ? "supported" : "too old: install Node " + engines.node.slice(2) + " or newer"));
   """, ["v18.19.0 too old: install Node 20.11 or newer", "v20.11.0 supported", "v20.9.0  too old: install Node 20.11 or newer", "v22.3.1  supported"], ["Comparing versions as strings."], "Add an .nvmrc value and check it too.", ["engines", "Node versions"], "npm", "project setup", difficulty="intermediate"),
  EX("project-layout", "Scaffolding a project", "What npm init and a sensible layout produce, generated as data.", """
    function scaffold(name) {
      const pkg = { name, version: "0.1.0", type: "module", main: "src/index.js", scripts: { start: "node src/index.js", test: "node --test", check: "npm run lint && npm test", lint: "eslint ." }, engines: { node: ">=20" }, devDependencies: { eslint: "^9.0.0" } };
      return {
        "package.json": JSON.stringify(pkg, null, 2),
        "src/index.js": "console.log('Hello from " + name + "');\\n",
        "test/index.test.js": "import test from 'node:test';\\n",
        ".gitignore": "node_modules/\\n.env\\n",
        "README.md": "# " + name + "\\n"
      };
    }
    const files = scaffold("task-cli");
    console.log(Object.keys(files).sort().join("\\n"));
    console.log(JSON.parse(files["package.json"]).scripts.check);
   """, [".gitignore\nREADME.md\npackage.json\nsrc/index.js\ntest/index.test.js", "npm run lint && npm test"], ["Skipping .gitignore and committing node_modules."], "Add a .nvmrc file with 20.", ["npm init", "project structure"], "npm", "project setup", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "test-script-name", "title": "npm test says no test specified", "objective": "Name scripts so npm shortcuts find them.",
   "starter": """
    const pkg = { scripts: { tests: "node --test", start: "node src/index.js" } };
    function npmTest(pkg) {
      return pkg.scripts.test ? "running: " + pkg.scripts.test : "Error: no test specified";
    }
    console.log(npmTest(pkg));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["running: node --test", "Error: no test specified", "undefined", "It throws"], "answer": 1, "explanation": "npm test looks for a script named exactly test."},
   "instructions": ["Predict, then run.", "Fix package.json (the `pkg` object) so `npm test` finds the script.", "Press **Run Tests**."],
   "sampleInput": "scripts", "expectedOutput": "running: node --test",
   "hints": ["What name does npm test look for?", "test, singular.", "Rename the tests key to test."],
   "solution": """
    const pkg = { scripts: { test: "node --test", start: "node src/index.js" } };
    function npmTest(pkg) {
      return pkg.scripts.test ? "running: " + pkg.scripts.test : "Error: no test specified";
    }
    console.log(npmTest(pkg));
   """,
   "tests": [{"name": "npm test runs", "kind": "output", "expect": ["running: node --test"]}]},
  {"type": "B", "slug": "validate-package", "title": "Validate a package.json", "objective": "Check package.json fields before publishing.",
   "starter": """
    // validatePackage(pkg) returns problems:
    //  - "name must be lowercase with no spaces" (allowed: a-z, 0-9, -, ., _ ; optional @scope/ prefix)
    //  - "version must be MAJOR.MINOR.PATCH"
    //  - "missing test script"
    //  - "eslint belongs in devDependencies" when eslint is in dependencies
    const good = { name: "@academy/task-cli", version: "1.2.0", scripts: { test: "node --test" }, dependencies: {}, devDependencies: { eslint: "^9.0.0" } };
    const bad = { name: "Task CLI", version: "1.2", scripts: {}, dependencies: { eslint: "^9.0.0" } };
    console.log(validatePackage(good));
    console.log(validatePackage(bad));
   """,
   "instructions": ["Write `validatePackage(pkg)`.", "Handle missing objects safely (`pkg.dependencies ?? {}`).", "Press **Run Tests**."],
   "sampleInput": "two packages", "expectedOutput": "[]\n[\"name must be lowercase with no spaces\", \"version must be MAJOR.MINOR.PATCH\", \"missing test script\", \"eslint belongs in devDependencies\"]",
   "hints": ["/^(@[a-z0-9-._]+\\/)?[a-z0-9-._]+$/.test(pkg.name)", "/^\\d+\\.\\d+\\.\\d+$/.test(pkg.version)", "\"eslint\" in (pkg.dependencies ?? {})"],
   "solution": """
    function validatePackage(pkg) {
      const problems = [];
      if (!/^(@[a-z0-9-._]+\\/)?[a-z0-9-._]+$/.test(pkg.name || "")) problems.push("name must be lowercase with no spaces");
      if (!/^\\d+\\.\\d+\\.\\d+$/.test(pkg.version || "")) problems.push("version must be MAJOR.MINOR.PATCH");
      if (!(pkg.scripts ?? {}).test) problems.push("missing test script");
      if ("eslint" in (pkg.dependencies ?? {})) problems.push("eslint belongs in devDependencies");
      return problems;
    }
    const good = { name: "@academy/task-cli", version: "1.2.0", scripts: { test: "node --test" }, dependencies: {}, devDependencies: { eslint: "^9.0.0" } };
    const bad = { name: "Task CLI", version: "1.2", scripts: {}, dependencies: { eslint: "^9.0.0" } };
    console.log(validatePackage(good));
    console.log(validatePackage(bad));
   """,
   "tests": [{"name": "Validates both", "kind": "output", "expect": ["[]", "[\"name must be lowercase with no spaces\", \"version must be MAJOR.MINOR.PATCH\", \"missing test script\", \"eslint belongs in devDependencies\"]"]}, {"name": "Missing scripts object", "kind": "value", "expr": "validatePackage({ name: \"x\", version: \"1.0.0\" })", "expect": ["missing test script"]}]},
  {"type": "C", "slug": "script-runner", "title": "Run scripts like npm", "objective": "Expand script references and pre/post hooks.",
   "starter": """
    // runScript(scripts, name) returns the list of shell commands npm would run, in order:
    //  - pre<name>, then <name>, then post<name> (when they exist)
    //  - inside any command, "npm run X" is replaced by X's own expanded commands (with its pre/post too)
    //  - commands joined with " && " are separate steps
    //  - a missing script throws Error('Missing script: "<name>"')
    const scripts = { lint: "eslint .", pretest: "npm run lint", test: "node --test", build: "vite build", check: "npm test && npm run build" };
    console.log(runScript(scripts, "check"));
   """,
   "instructions": ["Write `runScript(scripts, name)` recursively.", "Treat `npm test` and `npm start` as `npm run test` and `npm run start`.", "Press **Run Tests**."],
   "sampleInput": "check", "expectedOutput": "[\"eslint .\", \"node --test\", \"vite build\"]",
   "hints": ["Split each command on \" && \".", "Match /^npm (?:run )?(\\w[\\w:-]*)$/ to find references.", "Collect pre, main and post in a helper that returns an array, and flatten."],
   "solution": """
    function runScript(scripts, name) {
      if (!(name in scripts)) throw new Error('Missing script: "' + name + '"');
      const expand = (cmd) => cmd.split(" && ").flatMap((step) => {
        const m = /^npm (?:run )?([\\w:-]+)$/.exec(step.trim());
        return m ? runScript(scripts, m[1]) : [step.trim()];
      });
      const out = [];
      for (const s of ["pre" + name, name, "post" + name]) if (s in scripts) out.push(...expand(scripts[s]));
      return out;
    }
    const scripts = { lint: "eslint .", pretest: "npm run lint", test: "node --test", build: "vite build", check: "npm test && npm run build" };
    console.log(runScript(scripts, "check"));
   """,
   "tests": [{"name": "Expands check", "kind": "output", "expect": ["[\"eslint .\", \"node --test\", \"vite build\"]"]}, {"name": "Missing script", "kind": "value", "expr": "(() => { try { runScript({}, \"x\"); } catch (e) { return e.message; } })()", "expect": "Missing script: \"x\""}, {"name": "post hooks", "kind": "value", "expr": "runScript({ a: \"one\", posta: \"two\" }, \"a\")", "expect": ["one", "two"]}]}
 ],
 "prediction": {"code": "// package.json has \"type\": \"module\"\n// config.cjs contains: module.exports = { port: 3000 };\n", "question": "How does Node treat config.cjs?", "options": ["As an ES module", "As CommonJS", "It refuses to load it", "As JSON"], "answer": 1, "explanation": ".cjs is always CommonJS, whatever the package type."},
 "debugging": "debug-105",
 "scenario": {"title": "One command for everything", "text": "A team's README listed six commands to run before opening a pull request, and people skipped some. They added \"check\": \"npm run lint && npm test && npm run build\" to package.json and made CI run the same script. Now everyone, and the CI server, runs exactly the same steps.", "code": "const check = \"npm run lint && npm test && npm run build\";\nconsole.log(check.split(\" && \").length + \" steps\");\n"},
 "quiz": [
  Q("q-105-1", "Concept", "What does npm run build do?", ["Installs packages", "Runs the build script from package.json", "Publishes the package", "Deletes node_modules"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-105-2", "Concept", "What does \"type\": \"module\" change?", [".js files become ES modules", "It installs modules", "It enables TypeScript", "Nothing"], 0, ["Correct.", "No.", "No.", "It changes module handling."]),
  Q("q-105-3", "Predict the output", "Scripts: pretest, test. What runs for npm test?", ["Only test", "pretest, then test", "test, then pretest", "Nothing"], 1, ["pre hooks run too.", "Correct.", "Order is pre first.", "No."]),
  Q("q-105-4", "Identify the bug", "Why does import fail with \"Cannot use import statement outside a module\"?", ["Node is too new", "The .js file is CommonJS because package.json has no \"type\": \"module\"", "The import path is wrong", "npm is broken"], 1, ["No.", "Correct.", "That gives a different error.", "No."]),
  Q("q-105-5", "Concept", "What does npx eslint . do?", ["Installs eslint globally", "Runs the eslint command from the project (or a temporary download)", "Publishes eslint", "Creates a script"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-105-6", "Compare two solutions", "Making sure CI and developers run the same checks. Best?", ["A README list", "A single npm script used by both", "Ask nicely", "Run nothing"], 1, ["Easy to skip.", "Correct.", "No.", "No."])
 ],
 "summary": ["package.json holds metadata, dependencies and scripts.", "npm run runs scripts, with pre and post hooks.", "type, main, exports and bin control how the package is loaded and run.", "Pin Node with engines and give everyone one check script."],
 "relatedProject": "project-41", "next": "lesson-106",
 "prompts": PR("npm and package.json", "Explain npm scripts, npx and the module type using a recipe card as the analogy.", "Give me five package.json snippets and ask what each npm command does.", "My Node file fails with 'Cannot use import statement outside a module'.", "Create three exercises on scripts, module types and package validation.", "Review my package.json for misplaced dependencies and missing scripts.")
}
D105 = {"id": "debug-105", "slug": "script-and-chain", "lesson": "lesson-105", "level": 5, "category": "npm", "title": "The build runs even when tests fail", "env": "worker",
 "problem": "The release script should stop when tests fail, but it builds and deploys anyway. The simulator models how shells run commands joined with ; and &&.",
 "reproduce": ["Press **Run Code**.", "Check the exit code of the test step.", "Compare ; and && in the script."],
 "expected": "ran: test\nstopped: test failed", "actual": "ran: test, build, deploy",
 "broken": """
  const exitCodes = { "npm test": 1, "npm run build": 0, "npm run deploy": 0 };
  const script = "npm test ; npm run build ; npm run deploy";
  function run(script) {
    const ran = [];
    for (const part of script.split(/\\s*(;|&&)\\s*/)) {
      if (part === ";" || part === "&&") continue;
      const index = script.indexOf(part);
      const before = script.slice(0, index).trimEnd();
      if (before.endsWith("&&") && ran.length && exitCodes[ran[ran.length - 1]] !== 0) return "ran: " + ran.map((c) => c.split(" ").pop()).join(", ") + "\\nstopped: " + ran[ran.length - 1].split(" ").pop() + " failed";
      ran.push(part);
    }
    return "ran: " + ran.map((c) => c.split(" ").pop()).join(", ");
  }
  for (const line of run(script).split("\\n")) console.log(line);
 """,
 "fixed": """
  const exitCodes = { "npm test": 1, "npm run build": 0, "npm run deploy": 0 };
  const script = "npm test && npm run build && npm run deploy";
  function run(script) {
    const ran = [];
    for (const part of script.split(/\\s*(;|&&)\\s*/)) {
      if (part === ";" || part === "&&") continue;
      const index = script.indexOf(part);
      const before = script.slice(0, index).trimEnd();
      if (before.endsWith("&&") && ran.length && exitCodes[ran[ran.length - 1]] !== 0) return "ran: " + ran.map((c) => c.split(" ").pop()).join(", ") + "\\nstopped: " + ran[ran.length - 1].split(" ").pop() + " failed";
      ran.push(part);
    }
    return "ran: " + ran.map((c) => c.split(" ").pop()).join(", ");
  }
  for (const line of run(script).split("\\n")) console.log(line);
 """,
 "hints": ["How are the commands joined?", "; runs the next command whatever happened; && runs it only after success.", "Join the steps with && in the script."],
 "tests": [{"name": "Stops after failing tests", "kind": "output", "expect": ["ran: test", "stopped: test failed"]}],
 "rootCause": "The script joined steps with ;, which ignores exit codes, so a failing test did not stop the build and deploy.",
 "prevention": ["Chain dependent steps with &&.", "Check that a failing step really stops the pipeline.", "Let CI run the same script and fail loudly."]}

if __name__ == "__main__":
    for L in (L101, L102, L103, L104, L105): write_lesson(L)
    for D in (D101, D102, D103, D104, D105): write_debug(D)
    print("module 21 written")
