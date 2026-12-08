"""Module 22 · Node.js Fundamentals (Lessons 106–110)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

NODE_NOTE = "The code runner is a browser, so these lessons use `academy`, a small stand-in for Node.js: `academy.fs(files)` works like `node:fs/promises` over files kept in memory, `academy.path` like `node:path`, and `academy.process(options)` gives a `process` object with argv, env and stdout. The same code runs in real Node.js after you swap the stand-ins for the real modules, as each example shows in a comment."

# ------------------------------------------------------------------ Lesson 106
L106 = {
 "number": 106,
 "openingQuestion": "JavaScript started in the browser. What changes when the same language runs on a server or your laptop with no page, no window and no user clicking?",
 "objective": "Explain what Node.js is, how it differs from the browser, how its event loop handles input and output without blocking, and what the process object provides.",
 "prerequisites": ["lesson-080", "lesson-105"], "estimatedMinutes": 45, "skills": ["nodejs", "runtime"],
 "starter": {"code": "// In Node.js: const process = globalThis.process;\nconst process = academy.process({ script: \"hello.js\" });\nconsole.log(\"Node\", process.version, \"on\", process.platform);\nconsole.log(\"script:\", process.argv[1]);\nconsole.log(\"working folder:\", process.cwd());\n",
  "note": NODE_NOTE},
 "beginner": [
  "**Node.js** runs JavaScript outside the browser, using the same V8 engine as Chrome. You start a program with `node app.js` in a terminal.",
  "Node has no `document`, `window` or DOM, because there is no page. Instead it has modules for **files**, **networking**, **processes** and more.",
  "The global **process** object describes the running program: `process.argv` (the command-line words), `process.env` (environment variables), `process.cwd()` (the working folder) and `process.exit()`.",
  "Like the browser, Node runs one piece of JavaScript at a time and uses an **event loop**: slow work such as reading a file happens in the background and your callback or promise runs when it is done."
 ],
 "professional": [
  "Node is good at many simultaneous input/output tasks (servers, CLIs, build tools) because waiting for disk or network does not block the single JavaScript thread. CPU-heavy work does block it; move that to worker threads.",
  "Use the promise APIs (`node:fs/promises`) with async/await. The `...Sync` functions block the whole program and belong only in short scripts and startup code.",
  "Pin the Node version for a project (an `engines` field in package.json and an `.nvmrc` file) and use an LTS (long-term support) release in production.",
  "Write code that can run in both places only where it makes sense, and detect features (`typeof process !== \"undefined\"`) rather than guessing the environment."
 ],
 "definitions": [
  {"term": "Node.js", "definition": "A JavaScript runtime built on V8 for running JavaScript outside the browser."},
  {"term": "Runtime", "definition": "The environment that runs code and provides its built-in objects and APIs."},
  {"term": "process", "definition": "Node's global object describing the running program: argv, env, cwd, exit codes and standard streams."},
  {"term": "Non-blocking I/O", "definition": "Starting input or output work and continuing with other code until a callback or promise reports the result."},
  {"term": "LTS", "definition": "Long-term support: a Node release line that receives fixes for an extended period, recommended for production."}
 ],
 "visual": {"object": "object-084", "title": "Node runtime explorer", "caption": "See how process, modules, the event loop and background I/O fit together in a running Node program."},
 "examples": [
  EX("runtime-detect", "Which runtime am I in?", "Feature detection checks for the objects each runtime provides instead of guessing.", """
    function describe(env) {
      if (typeof env.document === "object") return "browser page";
      if (env.process && env.process.versions && env.process.versions.node) return "Node.js " + env.process.versions.node;
      if (typeof env.importScripts === "function") return "web worker";
      return "unknown";
    }
    const browserPage = { document: {}, window: {} };
    const node = { process: { versions: { node: "22.11.0" } } };
    const worker = { importScripts() {} };
    console.log(describe(browserPage));
    console.log(describe(node));
    console.log(describe(worker));
    console.log(describe({}));
   """, ["browser page", "Node.js 22.11.0", "web worker", "unknown"], ["Checking typeof window to detect Node, which breaks in web workers and some test tools."], "Add a check for Deno (a Deno global object).", ["feature detection", "runtimes"], "runtime", "tooling"),
  EX("non-blocking", "Reading a file does not block", "The read starts, other code runs, and the result arrives later through the promise.", """
    // In Node.js: import { readFile } from "node:fs/promises";
    const fs = academy.fs({ "notes.txt": "Buy milk\\nCall Sam" });
    console.log("1. start reading");
    fs.readFile("notes.txt", "utf8").then((text) => console.log("3. file has", text.split("\\n").length, "lines"));
    console.log("2. keep working while the disk is busy");
   """, ["1. start reading", "2. keep working while the disk is busy", "3. file has 2 lines"], ["Expecting the file contents on the line after readFile is called."], "Read two files and print which finishes first.", ["event loop", "promises", "I/O"], "runtime", "files", difficulty="intermediate"),
  EX("argv", "Command-line arguments", "process.argv holds the node path, the script path, then the words the user typed.", """
    // Run as: node greet.js Ada --shout
    const process = academy.process({ script: "greet.js", args: ["Ada", "--shout"] });
    const [, script, ...args] = process.argv;
    console.log("script:", script);
    const name = args.find((a) => !a.startsWith("--")) || "world";
    let greeting = "Hello, " + name + "!";
    if (args.includes("--shout")) greeting = greeting.toUpperCase();
    console.log(greeting);
   """, ["script: /project/greet.js", "HELLO, ADA!"], ["Reading process.argv[0] as the first user argument (it is the node executable)."], "Support a --times=3 option.", ["process.argv", "destructuring"], "runtime", "CLI", difficulty="intermediate"),
  EX("stdout", "Writing to standard output", "process.stdout.write prints without adding a newline, so you can build a line in pieces.", """
    const process = academy.process();
    const steps = ["install", "lint", "test", "build"];
    process.stdout.write("Pipeline: ");
    steps.forEach((step, i) => process.stdout.write(step + (i < steps.length - 1 ? " → " : "\\n")));
    process.stderr.write("warning: 1 test skipped\\n");
    process.stdout.write("done\\n");
   """, ["Pipeline: install → lint → test → build", "warning: 1 test skipped", "done"], ["Forgetting the final newline, so the shell prompt appears on the same line."], "Print a progress bar of # characters for 7 of 10 steps.", ["stdout", "stderr"], "runtime", "CLI", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "order-of-events", "title": "Order of events", "objective": "Predict and then control when a file read finishes relative to other code.",
   "starter": """
    const fs = academy.fs({ "config.json": "{\\"port\\": 8080}" });
    let port = 3000;
    fs.readFile("config.json", "utf8").then((text) => { port = JSON.parse(text).port; });
    console.log("listening on", port);
   """,
   "prediction": {"question": "Which port is printed?", "options": ["8080", "3000", "undefined", "An error"], "answer": 1, "explanation": "The log runs before the read finishes, so port still holds the default."},
   "instructions": ["Predict, then run.", "Make the log wait for the file: put the code in an async function and await the read, or log inside `.then`.", "The program should print `listening on 8080`.", "Press **Run Tests**."],
   "sampleInput": "config.json", "expectedOutput": "listening on 8080",
   "hints": ["When does the .then callback run?", "Await the readFile promise before logging.", "async function start() { const text = await fs.readFile(\"config.json\", \"utf8\"); ... } start();"],
   "solution": """
    const fs = academy.fs({ "config.json": "{\\"port\\": 8080}" });
    async function start() {
      let port = 3000;
      const text = await fs.readFile("config.json", "utf8");
      port = JSON.parse(text).port;
      console.log("listening on", port);
    }
    start();
   """,
   "tests": [{"name": "Uses the configured port", "kind": "output", "expect": ["listening on 8080"]}]},
  {"type": "B", "slug": "parse-args", "title": "Parse command-line arguments", "objective": "Turn process.argv into positional values and options.",
   "starter": """
    // parseArgs(argv) skips the first two entries and returns { positional: [...], options: {...} }.
    //   --name=value  -> options.name = "value"
    //   --flag        -> options.flag = true
    //   anything else -> positional
    const process = academy.process({ script: "todo.js", args: ["add", "Buy milk", "--priority=high", "--dry-run"] });
    const parsed = parseArgs(process.argv);
    console.log(JSON.stringify(parsed));
   """,
   "instructions": ["Write `parseArgs(argv)`.", "Split `--key=value` at the first `=`.", "Press **Run Tests**."],
   "sampleInput": "add \"Buy milk\" --priority=high --dry-run", "expectedOutput": "{\"positional\":[\"add\",\"Buy milk\"],\"options\":{\"priority\":\"high\",\"dry-run\":true}}",
   "hints": ["argv.slice(2) gives only the user's words.", "Check arg.startsWith(\"--\") first.", "const [key, ...rest] = arg.slice(2).split(\"=\"); options[key] = rest.length ? rest.join(\"=\") : true;"],
   "solution": """
    function parseArgs(argv) {
      const positional = [], options = {};
      for (const arg of argv.slice(2)) {
        if (arg.startsWith("--")) {
          const [key, ...rest] = arg.slice(2).split("=");
          options[key] = rest.length ? rest.join("=") : true;
        } else positional.push(arg);
      }
      return { positional, options };
    }
    const process = academy.process({ script: "todo.js", args: ["add", "Buy milk", "--priority=high", "--dry-run"] });
    const parsed = parseArgs(process.argv);
    console.log(JSON.stringify(parsed));
   """,
   "tests": [{"name": "Parses the example", "kind": "output", "expect": ["{\"positional\":[\"add\",\"Buy milk\"],\"options\":{\"priority\":\"high\",\"dry-run\":true}}"]},
             {"name": "Keeps = inside values", "kind": "value", "expr": "parseArgs([\"node\", \"x.js\", \"--filter=a=b\"]).options.filter", "expect": "a=b"},
             {"name": "No arguments", "kind": "value", "expr": "JSON.stringify(parseArgs([\"node\", \"x.js\"]))", "expect": "{\"positional\":[],\"options\":{}}"}]},
  {"type": "C", "slug": "line-stats", "title": "A file statistics script", "objective": "Write a small Node-style script that reads a file and reports statistics.",
   "starter": """
    // stats(fs, file) reads the file (utf8) and resolves to { lines, words, chars }
    //   lines: number of lines (a trailing newline does not start a new line)
    //   words: whitespace-separated words
    //   chars: length of the text
    // Then print: "<file>: <lines> lines, <words> words, <chars> chars"
    const fs = academy.fs({ "poem.txt": "Roses are red\\nViolets are blue\\n" });
   """,
   "instructions": ["Write `async function stats(fs, file)`.", "Print the report line for poem.txt.", "Press **Run Tests**."],
   "sampleInput": "poem.txt", "expectedOutput": "poem.txt: 2 lines, 6 words, 31 chars",
   "hints": ["const text = await fs.readFile(file, \"utf8\");", "Remove one trailing newline before counting lines; an empty file has 0 lines.", "words: text.split(/\\s+/).filter(Boolean).length"],
   "solution": """
    async function stats(fs, file) {
      const text = await fs.readFile(file, "utf8");
      const body = text.endsWith("\\n") ? text.slice(0, -1) : text;
      return { lines: body === "" ? 0 : body.split("\\n").length, words: text.split(/\\s+/).filter(Boolean).length, chars: text.length };
    }
    const fs = academy.fs({ "poem.txt": "Roses are red\\nViolets are blue\\n" });
    stats(fs, "poem.txt").then((s) => console.log(`poem.txt: ${s.lines} lines, ${s.words} words, ${s.chars} chars`));
   """,
   "tests": [{"name": "Prints the report", "kind": "output", "expect": ["poem.txt: 2 lines, 6 words, 31 chars"]},
             {"name": "Empty file", "kind": "value", "expr": "stats(academy.fs({ \"e.txt\": \"\" }), \"e.txt\").then((s) => JSON.stringify(s))", "expect": "{\"lines\":0,\"words\":0,\"chars\":0}"},
             {"name": "No trailing newline", "kind": "value", "expr": "stats(academy.fs({ \"a.txt\": \"one\\ntwo three\" }), \"a.txt\").then((s) => s.lines + \"/\" + s.words)", "expect": "2/3"}]}
 ],
 "prediction": {"code": "const fs = academy.fs({ \"a.txt\": \"A\" });\nfs.readFile(\"a.txt\", \"utf8\").then(() => console.log(\"read\"));\nsetTimeout(() => console.log(\"timer\"), 0);\nconsole.log(\"sync\");\n", "question": "What is printed first?", "options": ["read", "timer", "sync", "It varies"], "answer": 2, "explanation": "Synchronous code always finishes before any callback. (Here the stand-in's read resolves as a microtask, so read comes before timer; with a real disk, read usually comes later.)"},
 "debugging": "debug-106",
 "scenario": {"title": "A nightly export script", "text": "A small business runs `node export.js --since=2026-11-01` every night. The script reads the orders folder, builds a CSV and writes it for the accountant. Because file reads do not block, it can read many order files at once with Promise.all.", "code": "const process = academy.process({ script: \"export.js\", args: [\"--since=2026-11-01\"] });\nconsole.log(process.argv.slice(2));\n"},
 "quiz": [
  Q("q-106-1", "Concept", "Which of these exists in Node.js but not in a browser page?", ["document", "window", "process", "localStorage"], 2, ["Browser only.", "Browser only.", "Correct.", "Browser only (Node has none built in)."]),
  Q("q-106-2", "Concept", "What is in process.argv[2] for `node app.js build --watch`?", ["node", "app.js", "build", "--watch"], 2, ["That is index 0.", "That is index 1.", "Correct.", "That is index 3."]),
  Q("q-106-3", "Concept", "Why can one Node process serve many users at once?", ["It starts a thread per user", "Waiting for I/O does not block the JavaScript thread", "It is compiled to C", "It caches every page"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-106-4", "Identify the bug", "A server calls readFileSync on every request and slows down under load. Why?", ["readFileSync is deprecated", "Each sync read blocks all other requests until it finishes", "It returns a Buffer", "It ignores errors"], 1, ["It is not.", "Correct: use the promise API.", "Not the issue.", "No."]),
  Q("q-106-5", "Concept", "Which work blocks Node's event loop?", ["Waiting for a database", "A long CPU calculation", "Waiting for a timer", "Reading a file with fs/promises"], 1, ["Waiting is non-blocking.", "Correct.", "No.", "No."]),
  Q("q-106-6", "Compare two solutions", "Detecting Node: `typeof window === \"undefined\"` or `typeof process !== \"undefined\" && process.versions?.node`?", ["The first", "The second", "Both are equally good", "Neither works"], 1, ["Web workers also lack window.", "Correct: it checks for Node itself.", "No.", "The second works."])
 ],
 "summary": ["Node.js runs JavaScript outside the browser with V8.", "There is no DOM; there are modules for files, networks and processes.", "process gives argv, env, cwd and standard streams.", "I/O does not block; CPU-heavy work does."],
 "relatedProject": "project-41", "next": "lesson-107",
 "prompts": PR("Node.js and the runtime", "Explain how Node.js differs from browser JavaScript using a kitchen with one chef and many ovens as the analogy.", "Give me five snippets mixing synchronous code, promises and timers in Node and ask for the output order.", "My Node script prints the default value instead of the one from the config file it reads.", "Give me three small Node scripts to write that use process.argv and fs/promises.", "Review my Node script for blocking calls and missing error handling.")
}
D106 = {"id": "debug-106", "slug": "argv-offset", "lesson": "lesson-106", "level": 5, "category": "Node runtime", "title": "The greeting uses the wrong name", "env": "worker",
 "problem": "Running `node greet.js Ada` should print Hello, Ada! but prints a file path instead.",
 "reproduce": ["Press **Run Code**.", "Print the whole process.argv array.", "Count which index holds the user's word."],
 "expected": "Hello, Ada!", "actual": "Hello, /project/greet.js!",
 "broken": """
  const process = academy.process({ script: "greet.js", args: ["Ada"] });
  const name = process.argv[1] || "world";
  console.log("Hello, " + name + "!");
 """,
 "fixed": """
  const process = academy.process({ script: "greet.js", args: ["Ada"] });
  const name = process.argv[2] || "world";
  console.log("Hello, " + name + "!");
 """,
 "hints": ["What are the first two entries of process.argv?", "Index 0 is node, index 1 is the script, user words start at 2.", "Use process.argv[2], or process.argv.slice(2)."],
 "tests": [{"name": "Greets the user", "kind": "output", "expect": ["Hello, Ada!"]}],
 "rootCause": "process.argv starts with the node executable and the script path; the code read index 1, the script, instead of index 2.",
 "prevention": ["Always slice(2) before reading user arguments.", "Log process.argv once when writing a new CLI.", "Use a small argument parser (or node:util parseArgs)."]}

# ------------------------------------------------------------------ Lesson 107
L107 = {
 "number": 107,
 "openingQuestion": "Node has two module systems and a large built-in library. How do you know which `import` or `require` to write, and what do modules actually share?",
 "objective": "Use CommonJS and ES modules in Node, import built-in modules with the node: prefix, understand module caching and scope, and use Buffers and events.",
 "prerequisites": ["lesson-106", "lesson-091"], "estimatedMinutes": 50, "skills": ["nodejs", "modules"],
 "starter": {"code": "// A tiny model of how Node's require() works: run the module once, cache its exports.\nconst sources = { \"./counter.js\": \"let count = 0; module.exports = { next: () => ++count };\" };\nconst cache = {};\nfunction require(id) {\n  if (cache[id]) return cache[id].exports;\n  const module = { exports: {} };\n  cache[id] = module;\n  new Function(\"module\", \"exports\", \"require\", sources[id])(module, module.exports, require);\n  return module.exports;\n}\nconst a = require(\"./counter.js\");\nconst b = require(\"./counter.js\");\nconsole.log(a.next(), b.next(), a === b);\n",
  "note": NODE_NOTE + " Real Node loads modules from files; this lesson models the loader so you can see each step."},
 "beginner": [
  "Node supports two module systems. **CommonJS** uses `require()` and `module.exports`; **ES modules** use `import` and `export`, the same syntax as the browser.",
  "A file is treated as an ES module if it ends in `.mjs`, or ends in `.js` and the nearest package.json has `\"type\": \"module\"`. Otherwise `.js` is CommonJS.",
  "Built-in modules such as `node:fs`, `node:path`, `node:os` and `node:events` need no install. Write the `node:` prefix so it is clear they are built in.",
  "Each module has its own scope: top-level variables are private unless exported. A module runs **once**; every later import gets the same cached exports."
 ],
 "professional": [
  "Prefer ES modules for new code. In ES modules `__dirname` does not exist; use `import.meta.dirname` (Node 20.11+) or `fileURLToPath(new URL(\".\", import.meta.url))`.",
  "Because modules are cached singletons, a module that exports an object shares that object with every importer. That is useful for one database connection and a source of bugs for mutable state.",
  "Node's **EventEmitter** (node:events) is the publish/subscribe pattern used by streams, servers and processes: `on`, `once`, `emit` and `off`.",
  "A **Buffer** is Node's byte array (a Uint8Array subclass). Convert explicitly with `buffer.toString(\"utf8\")` and `Buffer.from(text, \"utf8\")`; byte length differs from string length for non-ASCII text."
 ],
 "definitions": [
  {"term": "CommonJS", "definition": "Node's original module system using require() and module.exports."},
  {"term": "ES module", "definition": "The standard JavaScript module system using import and export."},
  {"term": "Module cache", "definition": "The record of loaded modules; a module's code runs once and later imports reuse its exports."},
  {"term": "EventEmitter", "definition": "Node's class for emitting named events to registered listeners."},
  {"term": "Buffer", "definition": "Node's class for raw binary data, a subclass of Uint8Array."}
 ],
 "visual": {"object": "object-084", "title": "Node runtime explorer", "caption": "Follow a require() call through resolution, the module cache and the exports object."},
 "examples": [
  EX("module-type", "CommonJS or ES module?", "Node decides the module system from the file extension and package.json's type field.", """
    function moduleSystem(file, pkg) {
      if (file.endsWith(".mjs")) return "ES module";
      if (file.endsWith(".cjs")) return "CommonJS";
      if (file.endsWith(".js")) return pkg.type === "module" ? "ES module" : "CommonJS";
      return "not a module";
    }
    console.log("app.js  ", moduleSystem("app.js", {}));
    console.log("app.js  ", moduleSystem("app.js", { type: "module" }));
    console.log("tool.cjs", moduleSystem("tool.cjs", { type: "module" }));
    console.log("lib.mjs ", moduleSystem("lib.mjs", {}));
   """, ["app.js   CommonJS", "app.js   ES module", "tool.cjs CommonJS", "lib.mjs  ES module"], ["Writing import in a .js file without \"type\": \"module\" and getting \"Cannot use import statement outside a module\"."], "Add .json files, which require() can load directly.", ["CommonJS", "ES modules", "package.json type"], "modules", "tooling"),
  EX("module-scope", "Private by default", "A module's top-level variables stay private; only exports are visible to other files.", """
    function load(source) {
      const module = { exports: {} };
      new Function("module", "exports", source)(module, module.exports);
      return module.exports;
    }
    const prices = load(`
      const TAX = 0.13;                       // private
      function withTax(n) { return Math.round(n * (1 + TAX) * 100) / 100; }
      module.exports = { withTax };
    `);
    console.log(prices.withTax(10));
    console.log("TAX visible?", "TAX" in prices);
   """, ["11.3", "TAX visible? false"], ["Expecting a variable from another file to be available without exporting and importing it."], "Export TAX as a read-only getter.", ["module scope", "exports"], "modules", "shop", difficulty="intermediate"),
  EX("event-emitter", "A small EventEmitter", "Node's EventEmitter is publish/subscribe: listeners register by name and run in order when the event is emitted.", """
    // In Node.js: import { EventEmitter } from "node:events";
    class EventEmitter {
      #listeners = new Map();
      on(name, fn) { (this.#listeners.get(name) || this.#listeners.set(name, []).get(name)).push(fn); return this; }
      once(name, fn) { const wrap = (...a) => { this.off(name, wrap); fn(...a); }; return this.on(name, wrap); }
      off(name, fn) { this.#listeners.set(name, (this.#listeners.get(name) || []).filter((f) => f !== fn)); return this; }
      emit(name, ...args) { const list = [...(this.#listeners.get(name) || [])]; list.forEach((f) => f(...args)); return list.length > 0; }
    }
    const job = new EventEmitter();
    job.on("progress", (p) => console.log("progress", p + "%"));
    job.once("done", () => console.log("done (once)"));
    job.emit("progress", 50);
    job.emit("done");
    console.log("second done had listeners?", job.emit("done"));
   """, ["progress 50%", "done (once)", "second done had listeners? false"], ["Adding a listener inside a loop or request handler so listeners pile up (Node warns about a possible memory leak)."], "Add listenerCount(name).", ["EventEmitter", "publish/subscribe"], "modules", "jobs", difficulty="intermediate"),
  EX("buffers", "Bytes versus characters", "Text is stored as UTF-8 bytes; non-ASCII characters take more than one byte.", """
    // In Node.js: Buffer.from("café", "utf8")
    const encoder = new TextEncoder(), decoder = new TextDecoder();
    for (const word of ["cafe", "café", "🙂"]) {
      const bytes = encoder.encode(word);
      console.log(word.padEnd(5), "length", word.length, "bytes", bytes.length, [...bytes].map((b) => b.toString(16)).join(" "));
    }
    console.log(decoder.decode(new Uint8Array([0x68, 0x69])));
   """, ["cafe  length 4 bytes 4 63 61 66 65", "café  length 4 bytes 5 63 61 66 c3 a9", "🙂    length 2 bytes 4 f0 9f 99 82", "hi"], ["Using string length as a file size or Content-Length."], "Find the byte length of a JSON body for a Content-Length header.", ["Buffer", "UTF-8", "TextEncoder"], "modules", "files", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "shared-state", "title": "Shared module state", "objective": "See how a cached module shares state, and fix it with a factory.",
   "starter": """
    const sources = { "./cart.js": "const items = []; module.exports = { add: (x) => items.push(x), count: () => items.length };" };
    const cache = {};
    function require(id) {
      if (cache[id]) return cache[id].exports;
      const module = { exports: {} }; cache[id] = module;
      new Function("module", "exports", sources[id])(module, module.exports);
      return module.exports;
    }
    const aliceCart = require("./cart.js");
    const bobCart = require("./cart.js");
    aliceCart.add("book");
    console.log("bob has", bobCart.count());
   """,
   "prediction": {"question": "How many items does Bob's cart report?", "options": ["0", "1", "2", "An error"], "answer": 1, "explanation": "Both names point to the same cached module and its single items array."},
   "instructions": ["Predict, then run.", "Change the module to export `createCart()`, a factory that makes a new items array each call.", "Create one cart per user so Bob's count is 0.", "Press **Run Tests**."],
   "sampleInput": "two carts", "expectedOutput": "bob has 0",
   "hints": ["The module body runs only once.", "Move `const items = []` inside a function.", "module.exports = { createCart() { const items = []; return { add: ..., count: ... }; } }"],
   "solution": """
    const sources = { "./cart.js": "module.exports = { createCart() { const items = []; return { add: (x) => items.push(x), count: () => items.length }; } };" };
    const cache = {};
    function require(id) {
      if (cache[id]) return cache[id].exports;
      const module = { exports: {} }; cache[id] = module;
      new Function("module", "exports", sources[id])(module, module.exports);
      return module.exports;
    }
    const { createCart } = require("./cart.js");
    const aliceCart = createCart();
    const bobCart = createCart();
    aliceCart.add("book");
    console.log("bob has", bobCart.count());
   """,
   "tests": [{"name": "Separate carts", "kind": "output", "expect": ["bob has 0"]}]},
  {"type": "B", "slug": "resolve-specifier", "title": "Resolve an import", "objective": "Classify import specifiers the way Node's resolver does.",
   "starter": """
    // kind(specifier) returns:
    //   "builtin"  for node:fs, node:path ... (starts with "node:")
    //   "relative" for ./x.js and ../x.js
    //   "absolute" for /x.js
    //   "package"  for anything else (looked up in node_modules), e.g. "lodash" or "@scope/pkg"
    for (const s of ["node:fs", "./util.js", "../lib/db.js", "/srv/app.js", "express", "@acme/ui"]) console.log(s.padEnd(13), kind(s));
   """,
   "instructions": ["Write `kind(specifier)`.", "Press **Run Tests**."],
   "sampleInput": "six specifiers", "expectedOutput": "node:fs       builtin\n./util.js     relative\n../lib/db.js  relative\n/srv/app.js   absolute\nexpress       package\n@acme/ui      package",
   "hints": ["Check the prefixes in order.", "startsWith(\"./\") || startsWith(\"../\") is relative.", "if (s.startsWith(\"node:\")) return \"builtin\";"],
   "solution": """
    function kind(s) {
      if (s.startsWith("node:")) return "builtin";
      if (s.startsWith("./") || s.startsWith("../")) return "relative";
      if (s.startsWith("/")) return "absolute";
      return "package";
    }
    for (const s of ["node:fs", "./util.js", "../lib/db.js", "/srv/app.js", "express", "@acme/ui"]) console.log(s.padEnd(13), kind(s));
   """,
   "tests": [{"name": "Classifies the list", "kind": "output", "expect": ["node:fs       builtin", "./util.js     relative", "../lib/db.js  relative", "/srv/app.js   absolute", "express       package", "@acme/ui      package"]},
             {"name": "Dot without slash is a package", "kind": "value", "expr": "kind(\".env-loader\")", "expect": "package"}]},
  {"type": "C", "slug": "mini-require", "title": "Build a module loader", "objective": "Implement require() with caching and circular-dependency safety.",
   "starter": """
    // createRequire(sources) returns a require(id) function that:
    //  - throws Error("Cannot find module '<id>'") if the id is not in sources
    //  - runs each module once with (module, exports, require) and caches module.exports
    //  - puts the module in the cache BEFORE running it (so circular requires get the partial exports)
    const sources = {
      "./a.js": "exports.name = 'a'; const b = require('./b.js'); exports.sawB = b.name;",
      "./b.js": "const a = require('./a.js'); exports.name = 'b'; exports.sawA = a.name;"
    };
    const require = createRequire(sources);
    const a = require("./a.js");
    console.log(a.name, a.sawB, require("./b.js").sawA);
   """,
   "instructions": ["Write `createRequire(sources)`.", "Use `new Function(\"module\", \"exports\", \"require\", code)` to run a module.", "Press **Run Tests**."],
   "sampleInput": "two modules that require each other", "expectedOutput": "a b a",
   "hints": ["Keep a cache object inside createRequire.", "Create module = { exports: {} }, store it, then run the code.", "return module.exports at the end; check the cache first."],
   "solution": """
    function createRequire(sources) {
      const cache = {};
      function require(id) {
        if (cache[id]) return cache[id].exports;
        if (!(id in sources)) throw new Error("Cannot find module '" + id + "'");
        const module = { exports: {} };
        cache[id] = module;
        new Function("module", "exports", "require", sources[id])(module, module.exports, require);
        return module.exports;
      }
      return require;
    }
    const sources = {
      "./a.js": "exports.name = 'a'; const b = require('./b.js'); exports.sawB = b.name;",
      "./b.js": "const a = require('./a.js'); exports.name = 'b'; exports.sawA = a.name;"
    };
    const require = createRequire(sources);
    const a = require("./a.js");
    console.log(a.name, a.sawB, require("./b.js").sawA);
   """,
   "tests": [{"name": "Handles the cycle", "kind": "output", "expect": ["a b a"]},
             {"name": "Missing module", "kind": "value", "expr": "(() => { try { createRequire({})(\"./x.js\"); return \"no error\"; } catch (e) { return e.message; } })()", "expect": "Cannot find module './x.js'"},
             {"name": "Runs once", "kind": "value", "expr": "(() => { const r = createRequire({ \"./n.js\": \"module.exports = { n: Math.random() };\" }); return r(\"./n.js\") === r(\"./n.js\"); })()", "expect": True}]}
 ],
 "prediction": {"code": "const encoder = new TextEncoder();\nconsole.log(\"naïve\".length, encoder.encode(\"naïve\").length);\n", "question": "What is printed?", "options": ["5 5", "5 6", "6 6", "5 10"], "answer": 1, "explanation": "ï is one character but two UTF-8 bytes."},
 "debugging": "debug-107",
 "scenario": {"title": "One database connection for the whole app", "text": "A team's db.js module creates one connection pool and exports it. Because Node caches modules, every route file that imports db.js shares that pool instead of opening hundreds of connections.", "code": "let opened = 0;\nconst db = { pool: ++opened };\nconsole.log(\"pools opened:\", opened);\n"},
 "quiz": [
  Q("q-107-1", "Concept", "A .js file uses import, and package.json has no type field. What happens in Node?", ["It works", "SyntaxError: Cannot use import statement outside a module", "It is converted automatically", "Node asks which to use"], 1, ["Not without type: module (or detection in newer versions).", "Correct.", "No.", "No."]),
  Q("q-107-2", "Concept", "Why write `node:fs` instead of `fs`?", ["It is faster", "It makes clear the module is built in and cannot be shadowed by a package", "It is required", "It loads the sync API"], 1, ["No.", "Correct.", "Both work today.", "No."]),
  Q("q-107-3", "Predict the output", "Two files import the same counter module and each call next() once. What does the second call return?", ["1", "2", "0", "undefined"], 1, ["The module is shared.", "Correct.", "No.", "No."]),
  Q("q-107-4", "Concept", "What replaces __dirname in an ES module?", ["process.cwd()", "import.meta.dirname", "module.path", "window.location"], 1, ["That is the working folder, which can differ.", "Correct.", "CommonJS only.", "Browser only."]),
  Q("q-107-5", "Identify the bug", "A listener is added with emitter.on inside a function called on every request. What goes wrong?", ["Nothing", "Listeners accumulate, running many times and leaking memory", "Events stop firing", "It throws"], 1, ["It does go wrong.", "Correct: add once, or remove it.", "No.", "Node only warns."]),
  Q("q-107-6", "Concept", "How many bytes is \"é\" in UTF-8?", ["1", "2", "3", "4"], 1, ["No.", "Correct.", "No.", "No."])
 ],
 "summary": ["Node has CommonJS (require) and ES modules (import).", "Use node: for built-ins.", "Modules run once and are cached; exports are shared.", "EventEmitter and Buffer are core Node building blocks."],
 "relatedProject": "project-43", "next": "lesson-108",
 "prompts": PR("Node.js modules", "Explain CommonJS versus ES modules and module caching using a library that lends out the same book copy as the analogy.", "Give me five snippets about module caching and exports and ask what each prints.", "My Node script says Cannot use import statement outside a module.", "Give me three exercises that build small Node modules with clear exports.", "Review my module for shared mutable state and unclear exports.")
}
D107 = {"id": "debug-107", "slug": "emitter-leak", "lesson": "lesson-107", "level": 5, "category": "Node runtime", "title": "The log message repeats more each time", "env": "worker",
 "problem": "Each job should log `saved` once, but the third job logs it three times.",
 "reproduce": ["Press **Run Code**.", "Count the saved lines for each job.", "Find where the listener is added."],
 "expected": "job 1 saved\njob 2 saved\njob 3 saved", "actual": "job 1 saved, job 2 saved twice, job 3 saved three times",
 "broken": """
  const listeners = [];
  const store = { on: (fn) => listeners.push(fn), emit: (x) => listeners.forEach((fn) => fn(x)) };
  function runJob(n) {
    store.on((id) => console.log("job " + id + " saved"));
    store.emit(n);
  }
  [1, 2, 3].forEach(runJob);
 """,
 "fixed": """
  const listeners = [];
  const store = { on: (fn) => listeners.push(fn), emit: (x) => listeners.forEach((fn) => fn(x)) };
  store.on((id) => console.log("job " + id + " saved"));
  function runJob(n) {
    store.emit(n);
  }
  [1, 2, 3].forEach(runJob);
 """,
 "hints": ["How many listeners exist after three jobs?", "Each runJob call adds another listener.", "Register the listener once, outside runJob."],
 "tests": [{"name": "One line per job", "kind": "output", "expect": ["job 1 saved", "job 2 saved", "job 3 saved"]}],
 "rootCause": "A listener was registered inside a function that runs repeatedly, so listeners accumulated and each emit ran all of them.",
 "prevention": ["Register long-lived listeners once at startup.", "Use once() for one-time events and off() to clean up.", "Watch for Node's MaxListenersExceededWarning."]}

# ------------------------------------------------------------------ Lesson 108
L108 = {
 "number": 108,
 "openingQuestion": "Scripts that tidy folders, convert data or generate reports all read and write files. How do you do that safely, without losing data or crashing on a missing file?",
 "objective": "Read, write, append, list, create, rename and delete files and folders with fs/promises, build portable paths with node:path, and handle file-system errors by code.",
 "prerequisites": ["lesson-107"], "estimatedMinutes": 55, "skills": ["nodejs", "file-system"],
 "starter": {"code": "// In Node.js: import fs from \"node:fs/promises\"; import path from \"node:path\";\nconst fs = academy.fs({ \"data/notes.txt\": \"first note\\n\" });\nconst path = academy.path;\nasync function main() {\n  await fs.appendFile(\"data/notes.txt\", \"second note\\n\");\n  console.log(await fs.readFile(path.join(\"data\", \"notes.txt\"), \"utf8\"));\n  console.log(await fs.readdir(\"data\"));\n}\nmain();\n",
  "note": NODE_NOTE},
 "beginner": [
  "`node:fs/promises` gives async functions: `readFile`, `writeFile` (replaces the file), `appendFile` (adds to the end), `readdir`, `mkdir`, `stat`, `rename`, `unlink` (delete a file) and `rm`.",
  "Pass an encoding such as `\"utf8\"` to readFile to get a string; without it you get raw bytes (a Buffer).",
  "Build paths with `path.join(\"data\", \"notes.txt\")` instead of gluing strings with `/`, so the code works on Windows too. `path.basename`, `path.extname` and `path.dirname` split a path into parts.",
  "File operations fail for ordinary reasons: the file does not exist, the folder is missing, or permission is denied. Wrap them in try/catch and check `error.code`, such as `ENOENT` (no such file)."
 ],
 "professional": [
  "To avoid half-written files, write to a temporary file and then `rename` it over the target: a rename within one disk is atomic, so readers see the old file or the new one, never a mix.",
  "`mkdir(dir, { recursive: true })` creates missing parent folders and does not fail if the folder exists. `rm(dir, { recursive: true, force: true })` is powerful: double-check the path before calling it.",
  "Do not check `access()` and then read: the file can change between the calls. Just read and handle `ENOENT`.",
  "For large files use streams (`createReadStream`, readline) so memory stays flat; for many files, limit how many you process at once."
 ],
 "definitions": [
  {"term": "fs/promises", "definition": "Node's promise-based file-system API."},
  {"term": "Encoding", "definition": "How bytes map to text; utf8 is the usual choice."},
  {"term": "ENOENT", "definition": "The error code for \"no such file or directory\"."},
  {"term": "Atomic write", "definition": "Writing a temporary file and renaming it into place so readers never see a partial file."},
  {"term": "Absolute path", "definition": "A path from the root of the file system, such as /project/data/a.txt."}
 ],
 "visual": {"object": "object-084", "title": "Node runtime explorer", "caption": "Watch file operations leave the JavaScript thread and their promises settle later."},
 "examples": [
  EX("path-parts", "Working with paths", "node:path joins and splits paths without string mistakes.", """
    const path = academy.path;
    const file = path.join("reports", "2026", "..", "2027", "summary.csv");
    console.log(file);
    console.log(path.basename(file), "|", path.extname(file), "|", path.dirname(file));
    console.log(path.basename(file, ".csv"));
    console.log(path.resolve("reports", "a.csv"));
    console.log(JSON.stringify(path.parse("/srv/app/index.html")));
   """, ["reports/2027/summary.csv", "summary.csv | .csv | reports/2027", "summary", "/project/reports/a.csv", "{\"root\":\"/\",\"dir\":\"/srv/app\",\"base\":\"index.html\",\"ext\":\".html\",\"name\":\"index\"}"], ["Building paths with + \"/\" + and getting double slashes or wrong separators on Windows."], "Change the extension of a path from .csv to .json.", ["path.join", "path.parse"], "file system", "files"),
  EX("read-missing", "Handling a missing file", "Check error.code to treat a missing file as normal while still surfacing real errors.", """
    const fs = academy.fs({ "settings.json": "{\\"theme\\":\\"dark\\"}" });
    async function loadJson(file, fallback) {
      try {
        return JSON.parse(await fs.readFile(file, "utf8"));
      } catch (error) {
        if (error.code === "ENOENT") return fallback;
        throw error;
      }
    }
    (async () => {
      console.log(await loadJson("settings.json", {}));
      console.log(await loadJson("missing.json", { theme: "light" }));
      try { await fs.readFile("missing.json", "utf8"); } catch (e) { console.log(e.code, "-", e.message); }
    })();
   """, ["{theme: \"dark\"}", "{theme: \"light\"}", "ENOENT - ENOENT: no such file or directory, open 'missing.json'"], ["Catching every error and returning the fallback, which hides broken JSON or permission problems."], "Also return the fallback when the file is empty.", ["error.code", "ENOENT"], "file system", "settings", difficulty="intermediate"),
  EX("organize", "Organise a downloads folder", "List files, create folders by extension and move each file.", """
    const fs = academy.fs({ "downloads/photo.jpg": "x", "downloads/notes.txt": "y", "downloads/report.pdf": "z", "downloads/scan.JPG": "w" });
    const path = academy.path;
    async function organize(dir) {
      for (const entry of await fs.readdir(dir, { withFileTypes: true })) {
        if (!entry.isFile()) continue;
        const ext = path.extname(entry.name).slice(1).toLowerCase() || "other";
        await fs.mkdir(path.join(dir, ext), { recursive: true });
        await fs.rename(path.join(dir, entry.name), path.join(dir, ext, entry.name));
      }
    }
    organize("downloads").then(() => console.log(fs.tree()));
   """, ["downloads/\n  jpg/\n    photo.jpg\n    scan.JPG\n  pdf/\n    report.pdf\n  txt/\n    notes.txt"], ["Forgetting that extensions differ in case (.JPG and .jpg)."], "Skip hidden files whose names start with a dot.", ["readdir", "mkdir", "rename"], "file system", "file organiser", difficulty="intermediate"),
  EX("atomic-write", "Write safely with a temporary file", "Write the new content to a temp file, then rename it over the original.", """
    const fs = academy.fs({ "data/stock.json": "{\\"pens\\":10}" });
    async function writeJsonAtomic(file, data) {
      const tmp = file + ".tmp";
      await fs.writeFile(tmp, JSON.stringify(data, null, 2));
      await fs.rename(tmp, file);
    }
    (async () => {
      const stock = JSON.parse(await fs.readFile("data/stock.json", "utf8"));
      stock.pens -= 3;
      await writeJsonAtomic("data/stock.json", stock);
      console.log(await fs.readdir("data"));
      console.log((await fs.readFile("data/stock.json", "utf8")).replace(/\\s+/g, " "));
    })();
   """, ["[\"stock.json\"]", "{ \"pens\": 7 }"], ["Writing directly over an important file, so a crash mid-write leaves it corrupted."], "Keep the previous version as stock.json.bak before renaming.", ["atomic write", "rename"], "file system", "inventory", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "append-log", "title": "Keep the log history", "objective": "Use appendFile so earlier log lines are kept.",
   "starter": """
    const fs = academy.fs({ "app.log": "" });
    async function log(message) {
      await fs.writeFile("app.log", message + "\\n");
    }
    (async () => {
      await log("started");
      await log("user signed in");
      await log("stopped");
      console.log((await fs.readFile("app.log", "utf8")).trim().split("\\n"));
    })();
   """,
   "prediction": {"question": "How many lines does the log contain?", "options": ["3", "1", "0", "An error"], "answer": 1, "explanation": "writeFile replaces the whole file, so only the last message remains."},
   "instructions": ["Predict, then run.", "Change `log` so each message is added to the end of the file.", "Press **Run Tests**."],
   "sampleInput": "three messages", "expectedOutput": "[\"started\", \"user signed in\", \"stopped\"]",
   "hints": ["Which fs function adds instead of replacing?", "appendFile creates the file if needed.", "await fs.appendFile(\"app.log\", message + \"\\n\");"],
   "solution": """
    const fs = academy.fs({ "app.log": "" });
    async function log(message) {
      await fs.appendFile("app.log", message + "\\n");
    }
    (async () => {
      await log("started");
      await log("user signed in");
      await log("stopped");
      console.log((await fs.readFile("app.log", "utf8")).trim().split("\\n"));
    })();
   """,
   "tests": [{"name": "Keeps all lines", "kind": "output", "expect": ["[\"started\", \"user signed in\", \"stopped\"]"]}]},
  {"type": "B", "slug": "folder-size", "title": "Total size of a folder", "objective": "Walk a folder tree recursively and add up file sizes.",
   "starter": """
    // folderSize(fs, dir) resolves to the total size in bytes of every file under dir, including subfolders.
    const fs = academy.fs({ "site/index.html": "<h1>Hi</h1>", "site/css/main.css": "body{}", "site/js/app.js": "go();", "site/js/lib/x.js": "1" });
    folderSize(fs, "site").then((n) => console.log("site:", n, "bytes"));
   """,
   "instructions": ["Write `async function folderSize(fs, dir)`.", "Use readdir with withFileTypes, stat for files and recursion for folders.", "Press **Run Tests**."],
   "sampleInput": "site folder", "expectedOutput": "site: 23 bytes",
   "hints": ["For each entry, build its path with academy.path.join(dir, entry.name).", "If entry.isDirectory(), add await folderSize(fs, full).", "Otherwise add (await fs.stat(full)).size."],
   "solution": """
    async function folderSize(fs, dir) {
      let total = 0;
      for (const entry of await fs.readdir(dir, { withFileTypes: true })) {
        const full = academy.path.join(dir, entry.name);
        total += entry.isDirectory() ? await folderSize(fs, full) : (await fs.stat(full)).size;
      }
      return total;
    }
    const fs = academy.fs({ "site/index.html": "<h1>Hi</h1>", "site/css/main.css": "body{}", "site/js/app.js": "go();", "site/js/lib/x.js": "1" });
    folderSize(fs, "site").then((n) => console.log("site:", n, "bytes"));
   """,
   "tests": [{"name": "Adds every file", "kind": "output", "expect": ["site: 23 bytes"]},
             {"name": "Empty folder", "kind": "value", "expr": "folderSize(academy.fs({ \"e/\": \"\" }), \"e\")", "expect": 0}]},
  {"type": "C", "slug": "backup-tool", "title": "A backup command", "objective": "Copy changed text files into a dated backup folder and report what happened.",
   "starter": """
    // backup(fs, srcDir, destDir) copies every .txt or .md file in srcDir (not subfolders) into destDir.
    //  - create destDir if needed
    //  - skip a file if destDir already has a file with the same name AND the same content
    //  - resolve to { copied: [names], skipped: [names] } (names sorted)
    const fs = academy.fs({
      "notes/a.md": "alpha", "notes/b.txt": "beta", "notes/c.png": "img",
      "backup/2026-12-07/a.md": "alpha"
    });
    backup(fs, "notes", "backup/2026-12-07").then((r) => console.log(JSON.stringify(r)));
   """,
   "instructions": ["Write `async function backup(fs, srcDir, destDir)`.", "Compare contents with readFile before copying.", "Press **Run Tests**."],
   "sampleInput": "notes folder", "expectedOutput": "{\"copied\":[\"b.txt\"],\"skipped\":[\"a.md\"]}",
   "hints": ["await fs.mkdir(destDir, { recursive: true });", "Read the destination in try/catch: ENOENT means it is not there yet.", "Filter names with /\\.(txt|md)$/."],
   "solution": """
    async function backup(fs, srcDir, destDir) {
      const path = academy.path;
      await fs.mkdir(destDir, { recursive: true });
      const copied = [], skipped = [];
      for (const name of await fs.readdir(srcDir)) {
        if (!/\\.(txt|md)$/.test(name)) continue;
        const text = await fs.readFile(path.join(srcDir, name), "utf8");
        let existing = null;
        try { existing = await fs.readFile(path.join(destDir, name), "utf8"); } catch (e) { if (e.code !== "ENOENT") throw e; }
        if (existing === text) { skipped.push(name); continue; }
        await fs.writeFile(path.join(destDir, name), text);
        copied.push(name);
      }
      return { copied: copied.sort(), skipped: skipped.sort() };
    }
    const fs = academy.fs({
      "notes/a.md": "alpha", "notes/b.txt": "beta", "notes/c.png": "img",
      "backup/2026-12-07/a.md": "alpha"
    });
    backup(fs, "notes", "backup/2026-12-07").then((r) => console.log(JSON.stringify(r)));
   """,
   "tests": [{"name": "Copies only changed text files", "kind": "output", "expect": ["{\"copied\":[\"b.txt\"],\"skipped\":[\"a.md\"]}"]},
             {"name": "Creates the folder", "kind": "value", "expr": "(async () => { const f = academy.fs({ \"s/x.txt\": \"1\" }); await backup(f, \"s\", \"d/e\"); return f.readFile(\"d/e/x.txt\", \"utf8\"); })()", "expect": "1"},
             {"name": "Changed content is copied", "kind": "value", "expr": "(async () => { const f = academy.fs({ \"s/x.txt\": \"new\", \"d/x.txt\": \"old\" }); return JSON.stringify(await backup(f, \"s\", \"d\")); })()", "expect": "{\"copied\":[\"x.txt\"],\"skipped\":[]}"}]}
 ],
 "prediction": {"code": "const path = academy.path;\nconsole.log(path.join(\"a\", \"/b\", \"../c\", \"d.txt\"));\n", "question": "What is printed?", "options": ["a/b/../c/d.txt", "a/c/d.txt", "/b/c/d.txt", "a//b/c/d.txt"], "answer": 1, "explanation": "join normalises the result: duplicate slashes collapse and .. removes b."},
 "debugging": "debug-108",
 "scenario": {"title": "A photo organiser", "text": "A photographer's script sorts thousands of camera files into year and month folders by reading each file's date. It uses mkdir with recursive, rename to move files, and logs every move so a mistake can be undone.", "code": "const path = academy.path;\nconsole.log(path.join(\"photos\", \"2026\", \"11\", \"IMG_2041.jpg\"));\n"},
 "quiz": [
  Q("q-108-1", "Concept", "What is the difference between writeFile and appendFile?", ["None", "writeFile replaces the content; appendFile adds to the end", "appendFile is synchronous", "writeFile cannot create files"], 1, ["There is one.", "Correct.", "No.", "It can."]),
  Q("q-108-2", "Concept", "What does error.code ENOENT mean?", ["Permission denied", "No such file or directory", "Disk full", "File already exists"], 1, ["That is EACCES.", "Correct.", "That is ENOSPC.", "That is EEXIST."]),
  Q("q-108-3", "Predict the output", "What does path.extname(\"archive.tar.gz\") return?", [".tar.gz", ".gz", "gz", "tar.gz"], 1, ["Only the last extension.", "Correct.", "It includes the dot.", "No."]),
  Q("q-108-4", "Identify the bug", "readFile(\"data.json\") then JSON.parse(result) fails with an odd error. Why?", ["The file is empty", "Without an encoding readFile returns bytes, not a string", "JSON.parse is async", "Paths need ./"], 1, ["Possible, but not the usual cause here.", "Correct: pass \"utf8\".", "No.", "No."]),
  Q("q-108-5", "Concept", "Why write to a temp file and rename it?", ["It is faster", "Readers never see a half-written file", "It saves disk space", "It avoids permissions"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-108-6", "Compare two solutions", "`if (exists) read()` or `try { read() } catch (ENOENT)`?", ["Check first", "Try and handle the error", "Both are equally safe", "Neither"], 1, ["The file can change between the check and the read.", "Correct.", "No.", "The second is right."])
 ],
 "summary": ["Use fs/promises with await and an encoding.", "Build paths with node:path.", "Handle errors by code; ENOENT is common and normal.", "Write atomically and be careful with recursive deletes."],
 "relatedProject": "project-42", "next": "lesson-109",
 "prompts": PR("Node.js file system", "Explain reading, writing and appending files using a notebook you can rewrite or add pages to as the analogy.", "Give me five path.join and path.extname calls and ask what each returns.", "My Node script crashes with ENOENT when the output folder does not exist.", "Give me three file-processing scripts to write with fictional data.", "Review my file script for unsafe deletes, missing error handling and string-built paths.")
}
D108 = {"id": "debug-108", "slug": "mkdir-missing", "lesson": "lesson-108", "level": 5, "category": "File system", "title": "The report cannot be saved", "env": "worker",
 "problem": "The report script should save reports/2026/december.txt but fails with ENOENT.",
 "reproduce": ["Press **Run Code**.", "Read the error code and path.", "Check which folders exist."],
 "expected": "saved reports/2026/december.txt", "actual": "ENOENT: no such file or directory, open 'reports/2026/december.txt'",
 "broken": """
  const fs = academy.fs({ "notes.txt": "" });
  const path = academy.path;
  async function save(file, text) {
    await fs.writeFile(file, text);
    console.log("saved " + file);
  }
  save(path.join("reports", "2026", "december.txt"), "Sales: 12").catch((e) => console.log(e.message));
 """,
 "fixed": """
  const fs = academy.fs({ "notes.txt": "" });
  const path = academy.path;
  async function save(file, text) {
    await fs.mkdir(path.dirname(file), { recursive: true });
    await fs.writeFile(file, text);
    console.log("saved " + file);
  }
  save(path.join("reports", "2026", "december.txt"), "Sales: 12").catch((e) => console.log(e.message));
 """,
 "hints": ["Does the reports folder exist?", "writeFile creates files, not missing folders.", "Call fs.mkdir(path.dirname(file), { recursive: true }) first."],
 "tests": [{"name": "Saves the report", "kind": "output", "expect": ["saved reports/2026/december.txt"]}],
 "rootCause": "writeFile does not create parent folders; reports/2026 did not exist, so the open failed with ENOENT.",
 "prevention": ["Create the parent folder with mkdir recursive before writing.", "Read the path in ENOENT messages carefully.", "Test scripts on an empty output folder."]}

# ------------------------------------------------------------------ Lesson 109
L109 = {
 "number": 109,
 "openingQuestion": "The same code runs on your laptop, in tests and in production with different databases and keys. How does it know which settings to use without changing the code?",
 "objective": "Configure applications with environment variables and .env files, validate configuration at startup, keep secrets out of code and use exit codes correctly.",
 "prerequisites": ["lesson-108"], "estimatedMinutes": 45, "skills": ["nodejs", "configuration"],
 "starter": {"code": "const process = academy.process({ env: { NODE_ENV: \"production\", PORT: \"8080\" } });\nconst port = Number(process.env.PORT ?? 3000);\nconst debug = process.env.DEBUG === \"true\";\nconsole.log(`mode=${process.env.NODE_ENV} port=${port} debug=${debug}`);\n",
  "note": NODE_NOTE + " On your computer you would set these with `PORT=8080 node app.js` (macOS/Linux) or a .env file."},
 "beginner": [
  "**Environment variables** are named text values given to a program when it starts. In Node you read them from `process.env`, for example `process.env.PORT`.",
  "Every value in process.env is a **string** (or undefined). Convert numbers with `Number()` and compare booleans with `=== \"true\"`.",
  "A **.env** file lists `NAME=value` lines for local development. Node 20.6+ loads it with `node --env-file=.env app.js`; older projects use the dotenv package.",
  "Never commit real secrets. Add `.env` to `.gitignore` and commit a `.env.example` with placeholder values so teammates know what to set."
 ],
 "professional": [
  "Validate all configuration once at startup and fail fast with a clear message listing every missing or invalid value, instead of crashing later in a request.",
  "Export one frozen `config` object from a config module; the rest of the code reads config, never process.env directly. This keeps parsing in one place and makes testing easy.",
  "`NODE_ENV` (development, test, production) changes library behaviour; use it for that, and use explicit variables (LOG_LEVEL, FEATURE_X) for your own switches.",
  "Exit codes tell scripts and CI what happened: 0 for success, non-zero for failure. Set `process.exitCode = 1` and let the program finish rather than calling process.exit() mid-write."
 ],
 "definitions": [
  {"term": "Environment variable", "definition": "A named string value provided to a process by its environment."},
  {"term": ".env file", "definition": "A local file of NAME=value lines loaded into process.env for development."},
  {"term": "Fail fast", "definition": "Stopping immediately with a clear error when a required precondition is not met."},
  {"term": "Exit code", "definition": "The number a process returns when it ends; 0 means success."},
  {"term": "Secret", "definition": "A value such as an API key or password that must not be shared or committed."}
 ],
 "visual": {"object": "object-084", "title": "Node runtime explorer", "caption": "See where process.env comes from and how configuration flows into the app."},
 "examples": [
  EX("parse-env-file", "Parsing a .env file", "A small parser shows the format: comments, quotes and NAME=value lines.", """
    const text = `# local settings
    PORT=4000
    DATABASE_URL="postgres://localhost/shop_dev"
    GREETING='Hello, world'
    EMPTY=
    `;
    function parseEnv(text) {
      const out = {};
      for (const raw of text.split("\\n")) {
        const line = raw.trim();
        if (!line || line.startsWith("#")) continue;
        const i = line.indexOf("=");
        let value = line.slice(i + 1).trim();
        if (/^(["']).*\\1$/.test(value)) value = value.slice(1, -1);
        out[line.slice(0, i).trim()] = value;
      }
      return out;
    }
    console.log(parseEnv(text));
   """, ["{PORT: \"4000\", DATABASE_URL: \"postgres://localhost/shop_dev\", GREETING: \"Hello, world\", EMPTY: \"\"}"], ["Committing .env with real passwords to Git."], "Support `export NAME=value` lines.", [".env", "parsing"], "configuration", "tooling"),
  EX("typed-config", "Typed configuration with defaults", "Convert strings to the right types once, in one config module.", """
    function loadConfig(env) {
      return Object.freeze({
        port: Number(env.PORT ?? 3000),
        debug: env.DEBUG === "true",
        origins: (env.ALLOWED_ORIGINS ?? "").split(",").map((s) => s.trim()).filter(Boolean),
        mode: env.NODE_ENV ?? "development"
      });
    }
    const config = loadConfig(academy.process({ env: { PORT: "8080", DEBUG: "false", ALLOWED_ORIGINS: "https://shop.example, https://admin.example" } }).env);
    console.log(config.port + 1, config.debug, config.origins.length, config.mode);
    console.log(Object.isFrozen(config));
   """, ["8081 false 2 development", "true"], ["Writing if (process.env.DEBUG) and getting true for the string \"false\"."], "Add a timeoutMs setting that must be a positive number.", ["process.env", "type conversion"], "configuration", "web server", difficulty="intermediate"),
  EX("fail-fast", "Validate at startup", "Collect every problem and stop with one clear message.", """
    function validate(env) {
      const problems = [];
      if (!env.DATABASE_URL) problems.push("DATABASE_URL is required");
      if (env.PORT && !/^\\d+$/.test(env.PORT)) problems.push("PORT must be a whole number, got \\"" + env.PORT + "\\"");
      if (env.NODE_ENV === "production" && env.SESSION_SECRET?.length < 32) problems.push("SESSION_SECRET must be at least 32 characters in production");
      return problems;
    }
    const process = academy.process({ env: { NODE_ENV: "production", PORT: "80a", SESSION_SECRET: "short" } });
    const problems = validate(process.env);
    if (problems.length) {
      console.error("Invalid configuration:\\n- " + problems.join("\\n- "));
      process.exitCode = 1;
    }
    console.log("exit code", process.exitCode);
   """, ["Invalid configuration:\n- DATABASE_URL is required\n- PORT must be a whole number, got \"80a\"\n- SESSION_SECRET must be at least 32 characters in production", "exit code 1"], ["Discovering a missing variable only when the first user hits that code path."], "Mask secret values when printing the loaded configuration.", ["validation", "exit codes"], "configuration", "deployment", difficulty="intermediate"),
  EX("mask-secrets", "Logging configuration safely", "Print the configuration for debugging but hide anything that looks secret.", """
    const config = { PORT: "8080", DATABASE_URL: "postgres://app:hunter2@db/shop", API_KEY: "demo-key-1234567890", LOG_LEVEL: "info" };
    const secretName = /KEY|SECRET|TOKEN|PASSWORD/i;
    function mask(name, value) {
      if (secretName.test(name)) return value.slice(0, 4) + "…(" + value.length + " chars)";
      return value.replace(/\\/\\/([^:]+):[^@]+@/, "//$1:****@");
    }
    for (const [k, v] of Object.entries(config)) console.log(k.padEnd(12), mask(k, v));
   """, ["PORT         8080", "DATABASE_URL postgres://app:****@db/shop", "API_KEY      demo…(19 chars)", "LOG_LEVEL    info"], ["Logging process.env in full, which leaks keys into log files."], "Mask query-string tokens such as ?token=abc in URLs too.", ["secrets", "logging"], "configuration", "security", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "string-false", "title": "\"false\" is truthy", "objective": "Read a boolean environment variable correctly.",
   "starter": """
    const process = academy.process({ env: { MAINTENANCE: "false" } });
    if (process.env.MAINTENANCE) console.log("Site is in maintenance mode");
    else console.log("Site is open");
   """,
   "prediction": {"question": "What is printed?", "options": ["Site is open", "Site is in maintenance mode", "Nothing", "An error"], "answer": 1, "explanation": "\"false\" is a non-empty string, which is truthy."},
   "instructions": ["Predict, then run.", "Treat only the string `\"true\"` as on.", "Press **Run Tests**."],
   "sampleInput": "MAINTENANCE=false", "expectedOutput": "Site is open",
   "hints": ["What type is every env value?", "Compare with the string \"true\".", "if (process.env.MAINTENANCE === \"true\")"],
   "solution": """
    const process = academy.process({ env: { MAINTENANCE: "false" } });
    if (process.env.MAINTENANCE === "true") console.log("Site is in maintenance mode");
    else console.log("Site is open");
   """,
   "tests": [{"name": "Site stays open", "kind": "output", "expect": ["Site is open"]}]},
  {"type": "B", "slug": "env-example", "title": "Check against .env.example", "objective": "Report variables that .env.example lists but the environment is missing.",
   "starter": """
    // missingVars(exampleText, env) returns the names listed in .env.example (NAME=... lines, ignoring comments)
    // that are undefined or empty in env, in file order.
    const example = "# copy to .env\\nPORT=3000\\nDATABASE_URL=\\nAPI_KEY=your-key-here\\n# optional\\nLOG_LEVEL=info";
    const env = { PORT: "8080", API_KEY: "", LOG_LEVEL: "debug" };
    console.log(missingVars(example, env));
   """,
   "instructions": ["Write `missingVars(exampleText, env)`.", "Press **Run Tests**."],
   "sampleInput": ".env.example and env", "expectedOutput": "[\"DATABASE_URL\", \"API_KEY\"]",
   "hints": ["Split into lines and skip blanks and # comments.", "The name is the text before the first =.", "Keep names where !env[name]."],
   "solution": """
    function missingVars(exampleText, env) {
      return exampleText.split("\\n").map((l) => l.trim()).filter((l) => l && !l.startsWith("#") && l.includes("="))
        .map((l) => l.slice(0, l.indexOf("=")).trim()).filter((name) => !env[name]);
    }
    const example = "# copy to .env\\nPORT=3000\\nDATABASE_URL=\\nAPI_KEY=your-key-here\\n# optional\\nLOG_LEVEL=info";
    const env = { PORT: "8080", API_KEY: "", LOG_LEVEL: "debug" };
    console.log(missingVars(example, env));
   """,
   "tests": [{"name": "Lists missing names", "kind": "output", "expect": ["[\"DATABASE_URL\", \"API_KEY\"]"]},
             {"name": "Nothing missing", "kind": "value", "expr": "missingVars(\"A=1\", { A: \"x\" }).length", "expect": 0}]},
  {"type": "C", "slug": "config-loader", "title": "A configuration loader", "objective": "Turn a schema into validated, typed, frozen configuration.",
   "starter": """
    // loadConfig(schema, env) returns a frozen object or throws Error("Invalid configuration: <problems joined with '; '>")
    // schema entries: { type: "string" | "number" | "boolean", required?: true, default?: value }
    //  - number: must match /^-?\\d+(\\.\\d+)?$/   - boolean: only "true" or "false"
    //  - missing (undefined or "") and not required -> default (or undefined)
    const schema = { PORT: { type: "number", default: 3000 }, DEBUG: { type: "boolean", default: false }, DATABASE_URL: { type: "string", required: true } };
    const config = loadConfig(schema, { PORT: "8080", DATABASE_URL: "postgres://localhost/app" });
    console.log(JSON.stringify(config));
    try { loadConfig(schema, { PORT: "eighty", DEBUG: "yes" }); } catch (e) { console.log(e.message); }
   """,
   "instructions": ["Write `loadConfig(schema, env)`.", "Report problems as `NAME is required`, `NAME must be a number` or `NAME must be true or false`.", "Press **Run Tests**."],
   "sampleInput": "schema and env", "expectedOutput": "{\"PORT\":8080,\"DEBUG\":false,\"DATABASE_URL\":\"postgres://localhost/app\"}\nInvalid configuration: PORT must be a number; DEBUG must be true or false; DATABASE_URL is required",
   "hints": ["Loop over Object.entries(schema) in order.", "Collect problems in an array; throw once at the end.", "Convert with Number(raw) and raw === \"true\"."],
   "solution": """
    function loadConfig(schema, env) {
      const out = {}, problems = [];
      for (const [name, rule] of Object.entries(schema)) {
        const raw = env[name];
        if (raw === undefined || raw === "") {
          if (rule.required) problems.push(name + " is required");
          else out[name] = rule.default;
          continue;
        }
        if (rule.type === "number") {
          if (!/^-?\\d+(\\.\\d+)?$/.test(raw)) problems.push(name + " must be a number"); else out[name] = Number(raw);
        } else if (rule.type === "boolean") {
          if (raw !== "true" && raw !== "false") problems.push(name + " must be true or false"); else out[name] = raw === "true";
        } else out[name] = raw;
      }
      if (problems.length) throw new Error("Invalid configuration: " + problems.join("; "));
      return Object.freeze(out);
    }
    const schema = { PORT: { type: "number", default: 3000 }, DEBUG: { type: "boolean", default: false }, DATABASE_URL: { type: "string", required: true } };
    const config = loadConfig(schema, { PORT: "8080", DATABASE_URL: "postgres://localhost/app" });
    console.log(JSON.stringify(config));
    try { loadConfig(schema, { PORT: "eighty", DEBUG: "yes" }); } catch (e) { console.log(e.message); }
   """,
   "tests": [{"name": "Loads and validates", "kind": "output", "expect": ["{\"PORT\":8080,\"DEBUG\":false,\"DATABASE_URL\":\"postgres://localhost/app\"}", "Invalid configuration: PORT must be a number; DEBUG must be true or false; DATABASE_URL is required"]},
             {"name": "Result is frozen", "kind": "value", "expr": "Object.isFrozen(loadConfig({ A: { type: \"string\" } }, {}))", "expect": True},
             {"name": "Negative decimals", "kind": "value", "expr": "loadConfig({ T: { type: \"number\" } }, { T: \"-1.5\" }).T", "expect": -1.5}]}
 ],
 "prediction": {"code": "const env = academy.process({ env: { RETRIES: \"3\" } }).env;\nconsole.log(env.RETRIES + 1, Number(env.RETRIES) + 1, env.TIMEOUT ?? 500);\n", "question": "What is printed?", "options": ["4 4 500", "31 4 500", "31 4 undefined", "4 31 500"], "answer": 1, "explanation": "Env values are strings, so + joins them; Number converts; ?? supplies the default for an unset variable."},
 "debugging": "debug-109",
 "scenario": {"title": "Same code, three environments", "text": "A shop's API runs locally with a .env pointing at a test database, in CI with variables set by the pipeline, and in production with secrets from the hosting platform's secret store. The code is identical; only the environment changes.", "code": "for (const NODE_ENV of [\"development\", \"test\", \"production\"]) console.log(NODE_ENV, \"->\", NODE_ENV === \"production\" ? \"real database\" : \"test database\");\n"},
 "quiz": [
  Q("q-109-1", "Concept", "What type is process.env.PORT when set?", ["number", "string", "boolean", "It depends"], 1, ["No.", "Correct.", "No.", "Always a string."]),
  Q("q-109-2", "Concept", "What should be committed to Git?", [".env with real keys", ".env.example with placeholders", "Both", "Neither"], 1, ["Never.", "Correct.", "No.", "Commit the example."]),
  Q("q-109-3", "Predict the output", "With DEBUG=false, what does Boolean(process.env.DEBUG) return?", ["false", "true", "undefined", "An error"], 1, ["Non-empty strings are truthy.", "Correct.", "No.", "No."]),
  Q("q-109-4", "Concept", "Why validate configuration at startup?", ["To speed up requests", "To fail fast with a clear message before serving users", "Node requires it", "To encrypt values"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-109-5", "Identify the bug", "A CI script prints errors but the pipeline shows green. Why?", ["CI ignores logs", "The script exits with code 0", "stderr is disabled", "Tests are cached"], 1, ["Not the cause.", "Correct: set a non-zero exit code.", "No.", "No."]),
  Q("q-109-6", "Concept", "Which is a safe way to log configuration?", ["console.log(process.env)", "Log names with secret values masked", "Log only in production", "Never log anything"], 1, ["Leaks secrets.", "Correct.", "No.", "Some logging helps."])
 ],
 "summary": ["Configuration comes from the environment, not the code.", "Env values are strings: convert and validate once.", "Keep secrets in .env (ignored) and document them in .env.example.", "Fail fast and use exit codes."],
 "relatedProject": "project-44", "next": "lesson-110",
 "prompts": PR("environment variables and configuration", "Explain environment variables using a theatre where the same play runs with different props each night as the analogy.", "Give me five snippets reading process.env values and ask what each prints.", "My app ignores DEBUG=false and still logs debug output.", "Give me three configuration-validation exercises with fictional settings.", "Review my config module for unsafe defaults, leaked secrets and missing validation.")
}
D109 = {"id": "debug-109", "slug": "port-string", "lesson": "lesson-109", "level": 5, "category": "Configuration", "title": "The server picks a strange port", "env": "worker",
 "problem": "The admin server should listen on PORT + 1 (8081) but prints port 80801.",
 "reproduce": ["Press **Run Code**.", "Check the type of process.env.PORT.", "Look at how the admin port is calculated."],
 "expected": "admin port 8081", "actual": "admin port 80801",
 "broken": """
  const process = academy.process({ env: { PORT: "8080" } });
  const port = process.env.PORT || 3000;
  console.log("admin port " + (port + 1));
 """,
 "fixed": """
  const process = academy.process({ env: { PORT: "8080" } });
  const port = Number(process.env.PORT || 3000);
  console.log("admin port " + (port + 1));
 """,
 "hints": ["What does typeof process.env.PORT print?", "\"8080\" + 1 joins strings.", "Convert with Number() before adding."],
 "tests": [{"name": "Adds numerically", "kind": "output", "expect": ["admin port 8081"]}],
 "rootCause": "Environment variables are strings, so + concatenated \"8080\" and 1 instead of adding.",
 "prevention": ["Convert env values once in a config module.", "Validate numeric settings.", "Log typeof when values behave oddly."]}

# ------------------------------------------------------------------ Lesson 110
L110 = {
 "number": 110,
 "openingQuestion": "A good command-line tool feels obvious: --help explains it, mistakes give clear messages, and it can be used in scripts. What makes a CLI professional?",
 "objective": "Build command-line applications with subcommands, options, help text, input validation, readable output, standard streams and meaningful exit codes.",
 "prerequisites": ["lesson-109"], "estimatedMinutes": 55, "skills": ["nodejs", "cli"],
 "starter": {"code": "const process = academy.process({ script: \"tasks.js\", args: [\"add\", \"Write report\"] });\nconst [command, ...rest] = process.argv.slice(2);\nconst tasks = [\"Buy milk\"];\nif (command === \"add\") { tasks.push(rest.join(\" \")); console.log(\"Added:\", rest.join(\" \")); }\nelse if (command === \"list\") tasks.forEach((t, i) => console.log(i + 1 + \".\", t));\nelse { console.error(\"Unknown command: \" + command); process.exitCode = 1; }\nconsole.log(tasks.length, \"tasks\");\n",
  "note": NODE_NOTE},
 "beginner": [
  "A **CLI** (command-line interface) is a program you run in a terminal, such as `git` or `npm`. Many are written in Node.",
  "Most CLIs have **subcommands** (`tasks add`, `tasks list`), **positional arguments** (`\"Write report\"`) and **options** (`--done`, `--format=json`).",
  "Always provide `--help`: what the tool does, its commands, its options and an example. Print it when the user makes a mistake too.",
  "Print results to **stdout** and errors to **stderr**, and set a non-zero exit code on failure, so other scripts can use your tool."
 ],
 "professional": [
  "Make output useful for humans by default and for programs on request (`--json`), and keep the JSON shape stable once people depend on it.",
  "Add `\"bin\": { \"tasks\": \"./bin/tasks.js\" }` to package.json and a `#!/usr/bin/env node` first line so `npm link` or a global install creates the `tasks` command.",
  "Node's built-in `util.parseArgs` handles options with types, short flags and defaults; reach for a library such as commander only when you need more.",
  "Keep logic in plain functions that take arguments and return results, and keep the CLI layer thin. Then the logic is easy to test without a terminal."
 ],
 "definitions": [
  {"term": "CLI", "definition": "A program used through typed commands in a terminal."},
  {"term": "Subcommand", "definition": "A named action within a CLI, such as add in tasks add."},
  {"term": "Option (flag)", "definition": "A named setting such as --json or --limit=5."},
  {"term": "stdout / stderr", "definition": "Standard output for results and standard error for messages and errors."},
  {"term": "Shebang", "definition": "A first line like #!/usr/bin/env node that tells the system which program runs the file."}
 ],
 "visual": {"object": "object-084", "title": "Node runtime explorer", "caption": "Follow a command from argv through parsing and dispatch to output and an exit code."},
 "examples": [
  EX("help-text", "Helpful --help output", "Generate help from a description of the commands so it never gets out of date.", """
    const cli = {
      name: "tasks", summary: "Manage a simple task list.",
      commands: { add: "Add a task: tasks add <text>", list: "List tasks (--done to include finished)", done: "Mark a task finished: tasks done <number>" }
    };
    function help(cli) {
      const width = Math.max(...Object.keys(cli.commands).map((c) => c.length));
      return [cli.name + " - " + cli.summary, "", "Commands:", ...Object.entries(cli.commands).map(([c, d]) => "  " + c.padEnd(width) + "  " + d), "", "Example: " + cli.name + " add \\"Buy milk\\""].join("\\n");
    }
    console.log(help(cli));
   """, ["tasks - Manage a simple task list.\n\nCommands:\n  add   Add a task: tasks add <text>\n  list  List tasks (--done to include finished)\n  done  Mark a task finished: tasks done <number>\n\nExample: tasks add \"Buy milk\""], ["Writing help text by hand and forgetting to update it when commands change."], "Add an options section to the help.", ["help text", "padEnd"], "CLI", "task manager"),
  EX("dispatch", "Dispatching subcommands", "A table of command handlers replaces a long if/else chain.", """
    const tasks = [{ text: "Buy milk", done: false }, { text: "Pay rent", done: true }];
    const commands = {
      list: (args) => tasks.filter((t) => args.includes("--done") || !t.done).map((t, i) => `${i + 1}. [${t.done ? "x" : " "}] ${t.text}`),
      add: (args) => { tasks.push({ text: args.join(" "), done: false }); return ["Added task " + tasks.length]; },
      count: () => [tasks.length + " tasks"]
    };
    function run(argv) {
      const [name, ...args] = argv;
      const handler = commands[name];
      if (!handler) return { code: 1, err: [`Unknown command "${name}". Try: ${Object.keys(commands).join(", ")}`] };
      return { code: 0, out: handler(args) };
    }
    console.log(run(["list"]).out.join("\\n"));
    console.log(run(["add", "Call", "Sam"]).out[0]);
    console.log(run(["list", "--done"]).out.join("\\n"));
    console.log(run(["remove"]));
   """, ["1. [ ] Buy milk", "Added task 3", "1. [ ] Buy milk\n2. [x] Pay rent\n3. [ ] Call Sam", "{code: 1, err: [\"Unknown command \\\"remove\\\". Try: list, add, count\"]}"], ["Exiting with 0 after an unknown command, so scripts think it worked."], "Add a done <number> command that validates the number.", ["dispatch table", "exit codes"], "CLI", "task manager", difficulty="intermediate"),
  EX("table-output", "Readable tables and JSON", "Human-friendly aligned columns by default, machine-friendly JSON with --json.", """
    const rows = [{ file: "index.html", kb: 12.4 }, { file: "app.js", kb: 148.25 }, { file: "logo.svg", kb: 3 }];
    function render(rows, json) {
      if (json) return JSON.stringify(rows);
      const w = Math.max(...rows.map((r) => r.file.length));
      return rows.map((r) => r.file.padEnd(w) + "  " + r.kb.toFixed(1).padStart(6) + " KB").join("\\n");
    }
    console.log(render(rows, false));
    console.log(render(rows, true));
   """, ["index.html    12.4 KB\napp.js       148.3 KB\nlogo.svg       3.0 KB", "[{\"file\":\"index.html\",\"kb\":12.4},{\"file\":\"app.js\",\"kb\":148.25},{\"file\":\"logo.svg\",\"kb\":3}]"], ["Mixing progress messages into JSON output, which breaks anything parsing it."], "Add a total row in human mode only.", ["formatting", "--json"], "CLI", "reporting", difficulty="intermediate"),
  EX("full-cli", "A complete small CLI", "Parse options, validate input, write results to stdout and errors to stderr, and set the exit code.", """
    async function main(process, fs) {
      const args = process.argv.slice(2);
      if (args.includes("--help") || args.length === 0) { process.stdout.write("usage: wordcount <file> [--top=N]\\n"); return; }
      const file = args.find((a) => !a.startsWith("--"));
      const top = Number((args.find((a) => a.startsWith("--top=")) || "--top=3").split("=")[1]);
      if (!Number.isInteger(top) || top < 1) { process.stderr.write("error: --top must be a positive whole number\\n"); process.exitCode = 2; return; }
      let text;
      try { text = await fs.readFile(file, "utf8"); }
      catch (e) { process.stderr.write("error: cannot read " + file + " (" + e.code + ")\\n"); process.exitCode = 1; return; }
      const counts = {};
      for (const w of text.toLowerCase().match(/[a-z']+/g) || []) counts[w] = (counts[w] || 0) + 1;
      Object.entries(counts).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, top).forEach(([w, n]) => process.stdout.write(w + " " + n + "\\n"));
    }
    const fs = academy.fs({ "story.txt": "The cat saw the dog. The dog saw a bird." });
    (async () => {
      for (const args of [["story.txt", "--top=2"], ["nope.txt"], ["story.txt", "--top=zero"]]) {
        const p = academy.process({ script: "wordcount.js", args });
        await main(p, fs);
        console.log("exit", p.exitCode ?? 0);
      }
    })();
   """, ["the 3", "dog 2", "exit 0", "error: cannot read nope.txt (ENOENT)", "exit 1", "error: --top must be a positive whole number", "exit 2"], ["Throwing an uncaught error with a stack trace for ordinary user mistakes."], "Read from stdin when no file is given (in real Node).", ["CLI design", "stderr", "exit codes"], "CLI", "text tools", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "exit-code", "title": "Signal failure", "objective": "Set an exit code so scripts can detect an error.",
   "starter": """
    const process = academy.process({ script: "convert.js", args: ["data.xml"] });
    const file = process.argv[2];
    if (!file.endsWith(".csv")) {
      console.log("Only .csv files are supported");
    }
    console.log("exit code:", process.exitCode ?? 0);
   """,
   "prediction": {"question": "What exit code is reported?", "options": ["1", "0", "undefined", "2"], "answer": 1, "explanation": "Nothing sets process.exitCode, so the program reports success."},
   "instructions": ["Predict, then run.", "Write the message to stderr with `console.error` and set `process.exitCode = 1`.", "Press **Run Tests**."],
   "sampleInput": "data.xml", "expectedOutput": "Only .csv files are supported\nexit code: 1",
   "hints": ["How does a calling script know this failed?", "Set the exit code inside the if.", "console.error(\"Only .csv files are supported\"); process.exitCode = 1;"],
   "solution": """
    const process = academy.process({ script: "convert.js", args: ["data.xml"] });
    const file = process.argv[2];
    if (!file.endsWith(".csv")) {
      console.error("Only .csv files are supported");
      process.exitCode = 1;
    }
    console.log("exit code:", process.exitCode ?? 0);
   """,
   "tests": [{"name": "Reports failure", "kind": "output", "expect": ["Only .csv files are supported", "exit code: 1"]}, {"name": "Uses stderr", "kind": "check", "code": "return /console\\.error|stderr\\.write/.test(__jspa.source);"}]},
  {"type": "B", "slug": "options-parser", "title": "Options with types and defaults", "objective": "Parse options against a small schema, like util.parseArgs.",
   "starter": """
    // parseOptions(args, schema) -> { values, positionals }
    // schema: { name: { type: "boolean" | "string", short?: "x", default?: any } }
    //  --name, -x            boolean true
    //  --name=value, --name value, -x value   for strings
    //  unknown option -> throw Error("Unknown option: <arg>")
    const schema = { json: { type: "boolean", short: "j", default: false }, limit: { type: "string", short: "n", default: "10" } };
    console.log(JSON.stringify(parseOptions(["report.csv", "-j", "--limit", "5"], schema)));
   """,
   "instructions": ["Write `parseOptions(args, schema)`.", "Start values from each default.", "Press **Run Tests**."],
   "sampleInput": "report.csv -j --limit 5", "expectedOutput": "{\"values\":{\"json\":true,\"limit\":\"5\"},\"positionals\":[\"report.csv\"]}",
   "hints": ["Map short letters to names first.", "Use a while loop with an index so a string option can take the next argument.", "Split --name=value at the first =."],
   "solution": """
    function parseOptions(args, schema) {
      const values = {}, positionals = [], byShort = {};
      for (const [name, rule] of Object.entries(schema)) { if ("default" in rule) values[name] = rule.default; if (rule.short) byShort[rule.short] = name; }
      let i = 0;
      while (i < args.length) {
        const arg = args[i++];
        if (!arg.startsWith("-")) { positionals.push(arg); continue; }
        let name, inline;
        if (arg.startsWith("--")) { [name, inline] = arg.slice(2).split(/=(.*)/s); } else name = byShort[arg.slice(1)];
        const rule = schema[name];
        if (!rule) throw new Error("Unknown option: " + arg);
        if (rule.type === "boolean") values[name] = true;
        else values[name] = inline !== undefined ? inline : args[i++];
      }
      return { values, positionals };
    }
    const schema = { json: { type: "boolean", short: "j", default: false }, limit: { type: "string", short: "n", default: "10" } };
    console.log(JSON.stringify(parseOptions(["report.csv", "-j", "--limit", "5"], schema)));
   """,
   "tests": [{"name": "Parses the example", "kind": "output", "expect": ["{\"values\":{\"json\":true,\"limit\":\"5\"},\"positionals\":[\"report.csv\"]}"]},
             {"name": "Defaults and = form", "kind": "value", "expr": "JSON.stringify(parseOptions([\"--limit=3\"], { json: { type: \"boolean\", default: false }, limit: { type: \"string\" } }).values)", "expect": "{\"json\":false,\"limit\":\"3\"}"},
             {"name": "Unknown option", "kind": "value", "expr": "(() => { try { parseOptions([\"--colour\"], {}); return \"none\"; } catch (e) { return e.message; } })()", "expect": "Unknown option: --colour"}]},
  {"type": "C", "slug": "todo-cli", "title": "A task-list CLI", "objective": "Build a tested CLI core with add, list and done commands that saves to a JSON file.",
   "starter": """
    // runCli(args, fs) resolves to { code, out } where out is an array of lines. Tasks live in tasks.json (an array).
    //   add <text...>  -> "Added 3: Call Sam"        (number = position in the list)
    //   list           -> "1. [ ] Buy milk" lines, or "No tasks" when empty
    //   done <n>       -> "Done: Buy milk"; invalid n -> code 1, out ["No task <n>"]
    //   anything else  -> code 1, out ["Usage: tasks add|list|done"]
    // A missing tasks.json means an empty list.
    const fs = academy.fs({ "tasks.json": JSON.stringify([{ text: "Buy milk", done: false }, { text: "Pay rent", done: false }]) });
    (async () => {
      for (const args of [["add", "Call", "Sam"], ["done", "1"], ["list"], ["done", "9"]]) {
        const r = await runCli(args, fs);
        console.log(r.code, r.out.join(" | "));
      }
    })().catch((e) => console.log(e.message));
   """,
   "instructions": ["Write `async function runCli(args, fs)`.", "Load tasks with a helper that treats ENOENT as [] and save after every change.", "Press **Run Tests**."],
   "sampleInput": "four commands", "expectedOutput": "0 Added 3: Call Sam\n0 Done: Buy milk\n0 1. [x] Buy milk | 2. [ ] Pay rent | 3. [ ] Call Sam\n1 No task 9",
   "hints": ["async function load(fs) { try { return JSON.parse(await fs.readFile(\"tasks.json\", \"utf8\")); } catch (e) { if (e.code === \"ENOENT\") return []; throw e; } }", "Validate done with Number.isInteger(n) && n >= 1 && n <= tasks.length.", "Save with fs.writeFile(\"tasks.json\", JSON.stringify(tasks))."],
   "solution": """
    async function load(fs) {
      try { return JSON.parse(await fs.readFile("tasks.json", "utf8")); }
      catch (e) { if (e.code === "ENOENT") return []; throw e; }
    }
    async function runCli(args, fs) {
      const [cmd, ...rest] = args;
      const tasks = await load(fs);
      const save = () => fs.writeFile("tasks.json", JSON.stringify(tasks));
      if (cmd === "add" && rest.length) {
        tasks.push({ text: rest.join(" "), done: false }); await save();
        return { code: 0, out: ["Added " + tasks.length + ": " + rest.join(" ")] };
      }
      if (cmd === "list") return { code: 0, out: tasks.length ? tasks.map((t, i) => `${i + 1}. [${t.done ? "x" : " "}] ${t.text}`) : ["No tasks"] };
      if (cmd === "done") {
        const n = Number(rest[0]);
        if (!Number.isInteger(n) || n < 1 || n > tasks.length) return { code: 1, out: ["No task " + rest[0]] };
        tasks[n - 1].done = true; await save();
        return { code: 0, out: ["Done: " + tasks[n - 1].text] };
      }
      return { code: 1, out: ["Usage: tasks add|list|done"] };
    }
    const fs = academy.fs({ "tasks.json": JSON.stringify([{ text: "Buy milk", done: false }, { text: "Pay rent", done: false }]) });
    (async () => {
      for (const args of [["add", "Call", "Sam"], ["done", "1"], ["list"], ["done", "9"]]) {
        const r = await runCli(args, fs);
        console.log(r.code, r.out.join(" | "));
      }
    })();
   """,
   "tests": [{"name": "Runs the commands", "kind": "output", "expect": ["0 Added 3: Call Sam", "0 Done: Buy milk", "0 1. [x] Buy milk | 2. [ ] Pay rent | 3. [ ] Call Sam", "1 No task 9"]},
             {"name": "Missing file is an empty list", "kind": "value", "expr": "runCli([\"list\"], academy.fs({})).then((r) => r.out[0])", "expect": "No tasks"},
             {"name": "Unknown command", "kind": "value", "expr": "runCli([\"zap\"], academy.fs({})).then((r) => r.code + \" \" + r.out[0])", "expect": "1 Usage: tasks add|list|done"},
             {"name": "Saves to disk", "kind": "value", "expr": "(async () => { const f = academy.fs({}); await runCli([\"add\", \"x\"], f); return f.readFile(\"tasks.json\", \"utf8\"); })()", "expect": "[{\"text\":\"x\",\"done\":false}]"}]}
 ],
 "prediction": {"code": "const p = academy.process({ args: [\"--limit\", \"5\"] });\nconst args = p.argv.slice(2);\nconsole.log(args.indexOf(\"--limit\"), args[args.indexOf(\"--limit\") + 1] * 2);\n", "question": "What is printed?", "options": ["0 10", "2 10", "0 55", "1 10"], "answer": 0, "explanation": "After slice(2), --limit is at index 0; \"5\" * 2 converts to the number 10."},
 "debugging": "debug-110",
 "scenario": {"title": "A CLI in a build pipeline", "text": "A team's `check-links` CLI prints broken links to stderr and exits with 1 when any are found. Their CI runs it after each build, so a broken link fails the pipeline before the site deploys.", "code": "const broken = [\"/old-page\"];\nconsole.log(broken.length ? \"exit 1: \" + broken.length + \" broken link\" : \"exit 0\");\n"},
 "quiz": [
  Q("q-110-1", "Concept", "Where should error messages go?", ["stdout", "stderr", "A file only", "Nowhere"], 1, ["That mixes them with results.", "Correct.", "Optional extra.", "Users need them."]),
  Q("q-110-2", "Concept", "What does the bin field in package.json do?", ["Lists binary files", "Maps a command name to a script so it can be run directly", "Builds the project", "Stores binary data"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-110-3", "Concept", "Why offer a --json option?", ["It is faster", "So other programs can parse the output reliably", "JSON is prettier", "It is required"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-110-4", "Identify the bug", "A CLI prints `Unknown command` but CI still passes. Why?", ["CI is broken", "The exit code is still 0", "stderr is ignored", "The command ran"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-110-5", "Concept", "What is #!/usr/bin/env node for?", ["A comment", "It tells the system to run the file with node", "It imports node", "It sets strict mode"], 1, ["It looks like one but is not.", "Correct.", "No.", "No."]),
  Q("q-110-6", "Compare two solutions", "CLI logic inside one big main() or in functions that return results with a thin CLI layer?", ["One main()", "Functions plus a thin CLI layer", "No difference", "Neither"], 1, ["Hard to test.", "Correct: testable without a terminal.", "There is.", "The second."])
 ],
 "summary": ["CLIs have subcommands, arguments and options.", "Provide --help and clear error messages.", "Results to stdout, errors to stderr, non-zero exit on failure.", "Keep logic in testable functions."],
 "relatedProject": "project-41", "next": "lesson-111",
 "prompts": PR("Node.js command-line applications", "Explain how a CLI processes a command using a restaurant order (dish, options, special requests) as the analogy.", "Give me five command lines and ask what process.argv.slice(2) contains for each.", "My CLI prints an error but my CI pipeline still passes.", "Give me three small CLI tools to build with fictional data and exact expected output.", "Review my CLI for unclear help, mixed stdout and stderr, and wrong exit codes.")
}
D110 = {"id": "debug-110", "slug": "json-noise", "lesson": "lesson-110", "level": 5, "category": "CLI", "title": "The --json output cannot be parsed", "env": "worker",
 "problem": "Another script runs `report --json` and parses the output, but JSON.parse fails.",
 "reproduce": ["Press **Run Code**.", "Look at every line written to stdout.", "Find what is not JSON."],
 "expected": "parsed 2 rows", "actual": "SyntaxError: Unexpected token",
 "broken": """
  const lines = [];
  const stdout = { write: (t) => lines.push(t) };
  const stderr = { write: () => {} };
  function report(json) {
    stdout.write("Loading data...\\n");
    const rows = [{ day: "Mon", sales: 4 }, { day: "Tue", sales: 7 }];
    stdout.write(json ? JSON.stringify(rows) : rows.map((r) => r.day + " " + r.sales).join("\\n"));
  }
  report(true);
  try { console.log("parsed " + JSON.parse(lines.join("")).length + " rows"); } catch (e) { console.log(e.name); }
 """,
 "fixed": """
  const lines = [];
  const stdout = { write: (t) => lines.push(t) };
  const stderr = { write: () => {} };
  function report(json) {
    stderr.write("Loading data...\\n");
    const rows = [{ day: "Mon", sales: 4 }, { day: "Tue", sales: 7 }];
    stdout.write(json ? JSON.stringify(rows) : rows.map((r) => r.day + " " + r.sales).join("\\n"));
  }
  report(true);
  try { console.log("parsed " + JSON.parse(lines.join("")).length + " rows"); } catch (e) { console.log(e.name); }
 """,
 "hints": ["What is the first thing written to stdout?", "Progress messages are not part of the result.", "Write progress to stderr."],
 "tests": [{"name": "Output is pure JSON", "kind": "output", "expect": ["parsed 2 rows"]}],
 "rootCause": "A progress message was written to stdout, so the JSON result was preceded by text that is not JSON.",
 "prevention": ["Send progress and diagnostics to stderr.", "Test --json output by parsing it.", "Keep machine-readable output free of decoration."]}

if __name__ == "__main__":
    for L in (L106, L107, L108, L109, L110): write_lesson(L)
    for D in (D106, D107, D108, D109, D110): write_debug(D)
    print("module 22 written")
