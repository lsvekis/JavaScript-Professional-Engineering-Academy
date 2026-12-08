"""Level 4 mastery assessments (Modules 16–20). Imported by assessments.py."""

def Q(id, band, skill, question, options, answer, explanations, code=None):
    q = {"id": id, "band": band, "skill": skill, "question": question, "options": options, "answer": answer, "explanations": explanations}
    if code: q["code"] = code
    return q

def practical_task(title, instructions, starter, tests, solution, **kw):
    t = {"title": title, "instructions": instructions, "starter": starter, "tests": tests, "solution": solution}
    t.update(kw)
    return t

m16 = [
 Q("m16-01", "m", "Execution order", "In what order are the lines printed?", ["A B C D", "A D C B", "A C D B", "A D B C"], 1, ["Timers and promises wait.", "Correct: sync, then the microtask, then the timer.", "D is synchronous.", "Microtasks run before timers."], 'console.log("A");\nsetTimeout(() => console.log("B"), 0);\nPromise.resolve().then(() => console.log("C"));\nconsole.log("D");'),
 Q("m16-02", "m", "Promises", "What does this print?", ["1", "2", "undefined", "Nothing"], 0, ["Correct: the first settlement wins.", "Later calls are ignored.", "It has a value.", "then runs."], 'new Promise((res) => { res(1); res(2); }).then(console.log);'),
 Q("m16-03", "m", "async/await", "What does an async function return?", ["Its return value", "A promise", "undefined", "A callback"], 1, ["It is wrapped.", "Correct.", "No.", "No."]),
 Q("m16-04", "m", "Promise chains", "Why does the second then receive undefined?", ["then is broken", "The first callback does not return the promise", "load fails", "Promises cannot chain"], 1, ["It works.", "Correct.", "It succeeds.", "They can."], 'p.then(() => { load(); }).then((data) => console.log(data));'),
 Q("m16-05", "m", "Combinators", "Which waits for every promise and never rejects?", ["Promise.all", "Promise.race", "Promise.allSettled", "Promise.any"], 2, ["Rejects on the first failure.", "Settles with the first.", "Correct.", "Rejects if all fail."]),
 Q("m16-06", "m", "Event loop", "Why does a 0 ms timer run 200 ms late?", ["Timers are inaccurate", "A long synchronous loop blocked the main thread", "0 means never", "The browser was idle"], 1, ["Not by that much.", "Correct.", "No.", "It was busy."]),
 Q("m16-07", "m", "async/await", "Two independent requests take 1 s each. Fastest correct way?", ["await one, then the other", "await Promise.all([a(), b()])", "Use callbacks", "setTimeout"], 1, ["About 2 s.", "Correct: about 1 s.", "Not faster.", "No."]),
 Q("m16-08", "m", "Errors", "How do you handle a rejected await?", ["if/else", "try/catch around the await", "It cannot fail", "window.onerror only"], 1, ["Not for exceptions.", "Correct.", "It can.", "Last resort."]),
]
p16 = practical_task("Load in parallel with a timeout",
 ["`delay(ms, value)` is provided. Write `withTimeout(promise, ms)` that rejects with `Error(\"Timed out\")` if the promise takes longer than `ms`.", "Write async `loadAll()` that runs `delay(30, \"a\")` and `delay(40, \"b\")` at the same time, each with a 100 ms timeout, and returns the array of results.", "Press **Run Code and Tests**."],
 'const delay = (ms, v) => new Promise((r) => setTimeout(() => r(v), ms));\n// write withTimeout and loadAll here\n\nconsole.log(await loadAll());\n',
 [{"name": "Loads both", "kind": "output", "expect": ["[\"a\", \"b\"]"]}, {"name": "Times out", "kind": "value", "expr": "withTimeout(delay(200, 1), 20).then(() => \"no timeout\", (e) => e.message)", "expect": "Timed out"}, {"name": "Passes fast values", "kind": "value", "expr": "withTimeout(delay(5, 7), 50)", "expect": 7}],
 'const delay = (ms, v) => new Promise((r) => setTimeout(() => r(v), ms));\nfunction withTimeout(promise, ms) {\n  return Promise.race([promise, new Promise((_, reject) => setTimeout(() => reject(new Error("Timed out")), ms))]);\n}\nasync function loadAll() {\n  return Promise.all([withTimeout(delay(30, "a"), 100), withTimeout(delay(40, "b"), 100)]);\n}\n\nconsole.log(await loadAll());\n')

m17 = [
 Q("m17-01", "m", "HTTP", "fetch gets a 404 response. What happens?", ["It rejects", "It resolves with res.ok false", "It returns null", "It retries"], 1, ["Only network failures reject.", "Correct.", "No.", "No."]),
 Q("m17-02", "m", "HTTP", "Which status family means a server problem?", ["2xx", "3xx", "4xx", "5xx"], 3, ["Success.", "Redirect.", "Client error.", "Correct."]),
 Q("m17-03", "m", "Fetch", "What is missing?", ["await before res.json()", "A method", "A header", "Nothing"], 0, ["Correct: json() returns a promise.", "GET is the default.", "Not needed.", "data is a promise."], 'const res = await fetch(url);\nconst data = res.json();\nconsole.log(data.name);'),
 Q("m17-04", "m", "Query parameters", "Safest way to add a search term to a URL?", ["String concatenation", "url.searchParams.set(\"q\", term)", "Put it in the body", "A cookie"], 1, ["Breaks on & and spaces.", "Correct: it encodes.", "Not for GET.", "No."]),
 Q("m17-05", "m", "POST", "The server answers 415. Likely cause?", ["Wrong URL", "Missing Content-Type: application/json", "Too much data", "No network"], 1, ["That would be 404.", "Correct.", "That would be 413.", "It responded."]),
 Q("m17-06", "m", "POST", "Why does the server receive a string inside a string?", ["The body was JSON.stringify'd twice", "fetch adds quotes", "POST is wrong", "Headers"], 0, ["Correct.", "It does not.", "No.", "No."]),
 Q("m17-07", "m", "Resilience", "Which response is worth retrying?", ["404", "422", "503", "401"], 2, ["Permanent.", "Fix the data.", "Correct: temporary.", "Needs credentials."]),
 Q("m17-08", "m", "Cancellation", "What does fetch do when its signal aborts?", ["Resolves with null", "Rejects with an AbortError", "Ignores it", "Retries"], 1, ["No.", "Correct.", "No.", "No."]),
]
p17 = practical_task("A careful API client",
 ["Write async `getJSON(path)` that fetches `https://api.example.com` + path, and throws `Error(\"HTTP <status>: <server error>\")` when the response is not ok (the server's message is in the JSON body's `error` field).", "Write async `orderTotal(items)` that POSTs `{ items }` as JSON to `/orders` and returns the `total` from the reply.", "Press **Run Code and Tests**."],
 '// write getJSON and orderTotal here\n\nconsole.log((await getJSON("/products/2")).name);\nconsole.log(await orderTotal([{ id: 2, qty: 2 }]));\n',
 [{"name": "Reads and posts", "kind": "output", "expect": ["Notebook", "9"]}, {"name": "Reports server errors", "kind": "value", "expr": "getJSON(\"/products/99\").then(() => \"no error\", (e) => e.message)", "expect": "HTTP 404: Product 99 not found"}, {"name": "Order validation errors are reported", "kind": "value", "expr": "orderTotal([]).then(() => \"no error\", (e) => e.message)", "expect": "HTTP 422: An order needs at least one item."}],
 'async function request(path, options) {\n  const res = await fetch("https://api.example.com" + path, options);\n  const body = await res.json();\n  if (!res.ok) throw new Error("HTTP " + res.status + ": " + body.error);\n  return body;\n}\nconst getJSON = (path) => request(path);\nasync function orderTotal(items) {\n  const order = await request("/orders", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ items }) });\n  return order.total;\n}\n\nconsole.log((await getJSON("/products/2")).name);\nconsole.log(await orderTotal([{ id: 2, qty: 2 }]));\n')

m18 = [
 Q("m18-01", "m", "Prototypes", "What does this print?", ["true", "false"], 1, ["map is inherited.", "Correct: it lives on Array.prototype."], 'console.log(Object.hasOwn([], "map"));'),
 Q("m18-02", "m", "Prototypes", "Why do all objects share one list?", ["The array is on the shared prototype", "Object.create copies", "push is wrong", "Strict mode"], 0, ["Correct.", "It links, not copies.", "No.", "No."], 'const proto = { list: [] };\nconst a = Object.create(proto), b = Object.create(proto);\na.list.push(1);'),
 Q("m18-03", "m", "Classes", "What must a subclass constructor do before using this?", ["Nothing", "Call super()", "Return this", "Call new"], 1, ["It throws otherwise.", "Correct.", "No.", "No."]),
 Q("m18-04", "m", "Classes", "Why is this undefined inside the method?", ["The method was passed as a callback and lost its object", "Classes have no this", "Strict mode is off", "It is static"], 0, ["Correct: use an arrow or bind.", "They do.", "Classes are strict.", "It is not."], 'setTimeout(this.tick, 100);'),
 Q("m18-05", "m", "Encapsulation", "Which field can only be used inside the class?", ["_balance", "#balance", "balance", "static balance"], 1, ["Only a convention.", "Correct.", "Public.", "On the class, public."]),
 Q("m18-06", "m", "Encapsulation", "Why can callers still break the rules?", ["The getter returns the private array itself", "# is wrong", "The class has no constructor", "JSON"], 0, ["Correct: return a copy.", "It is right.", "Not needed.", "No."], 'get items() { return this.#items; }'),
 Q("m18-07", "m", "Composition", "A Car uses an Engine. Best model?", ["class Car extends Engine", "Car has an engine property (composition)", "Engine extends Car", "One global object"], 1, ["A car is not an engine.", "Correct.", "No.", "No."]),
 Q("m18-08", "m", "Generators", "What does this print?", ["[1, 2, 3]", "[1, 2]", "[3]", "[]"], 1, ["The return value is not included.", "Correct.", "No.", "No."], 'function* g() { yield 1; yield 2; return 3; }\nconsole.log([...g()]);'),
]
p18 = practical_task("An iterable, encapsulated playlist",
 ["Write `class Playlist` with a private `#songs` array, `add(title)` (throws `TypeError(\"Title is required\")` for empty titles and returns `this`), a `size` getter and a `*[Symbol.iterator]()` that yields the titles.", "Press **Run Code and Tests**."],
 '// write the Playlist class here\n\nconst list = new Playlist().add("Intro").add("Theme");\nconsole.log(list.size, [...list].join(" > "));\n',
 [{"name": "Adds and iterates", "kind": "output", "expect": ["2 Intro > Theme"]}, {"name": "Songs are private", "kind": "value", "expr": "Object.keys(new Playlist().add(\"x\")).length", "expect": 0}, {"name": "Validates titles", "kind": "value", "expr": "(() => { try { new Playlist().add(\"\"); return \"accepted\"; } catch (e) { return e.name; } })()", "expect": "TypeError"}],
 'class Playlist {\n  #songs = [];\n  add(title) {\n    if (!title) throw new TypeError("Title is required");\n    this.#songs.push(title);\n    return this;\n  }\n  get size() { return this.#songs.length; }\n  *[Symbol.iterator]() { yield* this.#songs; }\n}\n\nconst list = new Playlist().add("Intro").add("Theme");\nconsole.log(list.size, [...list].join(" > "));\n')

m19 = [
 Q("m19-01", "m", "Modules", "How is a default export imported?", ["import { x } from \"./a.js\"", "import x from \"./a.js\"", "require(\"./a.js\")", "include \"./a.js\""], 1, ["That is a named export.", "Correct.", "CommonJS.", "No."]),
 Q("m19-02", "m", "Modules", "Two files import counter.js. How many times does it run?", ["Once", "Twice", "Never", "Every call"], 0, ["Correct: modules are evaluated once.", "Shared instance.", "It runs.", "No."]),
 Q("m19-03", "m", "Architecture", "Which import breaks the layering rule?", ["ui -> logic", "logic -> ui", "main -> ui", "api -> nothing"], 1, ["Fine.", "Correct: logic must not depend on the UI.", "Fine.", "Fine."]),
 Q("m19-04", "m", "Dependencies", "Does ^2.4.0 accept 3.0.0?", ["Yes", "No"], 1, ["A new major is excluded.", "Correct."]),
 Q("m19-05", "m", "Dependencies", "What makes every install identical?", ["node_modules in git", "A committed lockfile with npm ci", "Using ~ everywhere", "Deleting package.json"], 1, ["Never commit it.", "Correct.", "Still ranges.", "No."]),
 Q("m19-06", "m", "Patterns", "Which pattern lets subscribers react to events?", ["Factory", "Observer", "Adapter", "Singleton"], 1, ["Creates.", "Correct.", "Converts.", "One instance."]),
 Q("m19-07", "m", "Patterns", "Why pass fetch into a service instead of calling it directly?", ["Speed", "Tests can supply a fake", "Required by browsers", "Smaller files"], 1, ["No.", "Correct: dependency injection.", "No.", "No."]),
 Q("m19-08", "m", "Refactoring", "What must stay the same during a refactor?", ["The code", "The behaviour", "The file names", "Nothing"], 1, ["Structure changes.", "Correct.", "They can change.", "Behaviour must."]),
]
p19 = practical_task("A service with injected dependencies",
 ["Write `createCatalog({ fetchFn })` returning `{ get(id) }`. `get` fetches `https://api.example.com/products/<id>` with `fetchFn`, caches results by id, and throws `Error(\"Product <id> not found\")` when the response is not ok.", "Press **Run Code and Tests**."],
 'let calls = 0;\nconst countingFetch = (url) => { calls++; return fetch(url); };\n// write createCatalog here\n\nconst catalog = createCatalog({ fetchFn: countingFetch });\nconsole.log((await catalog.get(3)).name, (await catalog.get(3)).name, calls);\n',
 [{"name": "Caches results", "kind": "output", "expect": ["Water bottle Water bottle 1"]}, {"name": "Works with a fake fetch", "kind": "value", "expr": "createCatalog({ fetchFn: async () => ({ ok: true, json: async () => ({ name: \"Fake\" }) }) }).get(1).then((p) => p.name)", "expect": "Fake"}, {"name": "Missing product", "kind": "value", "expr": "createCatalog({ fetchFn: fetch }).get(42).then(() => \"no error\", (e) => e.message)", "expect": "Product 42 not found"}],
 'let calls = 0;\nconst countingFetch = (url) => { calls++; return fetch(url); };\nfunction createCatalog({ fetchFn }) {\n  const cache = new Map();\n  return {\n    async get(id) {\n      if (cache.has(id)) return cache.get(id);\n      const res = await fetchFn("https://api.example.com/products/" + id);\n      if (!res.ok) throw new Error("Product " + id + " not found");\n      const product = await res.json();\n      cache.set(id, product);\n      return product;\n    }\n  };\n}\n\nconst catalog = createCatalog({ fetchFn: countingFetch });\nconsole.log((await catalog.get(3)).name, (await catalog.get(3)).name, calls);\n')

m20 = [
 Q("m20-01", "m", "Canvas", "Where is (0, 0) on a canvas?", ["Centre", "Top-left", "Bottom-left", "Bottom-right"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m20-02", "m", "Canvas", "Why do old frames stay visible?", ["The canvas is not cleared each frame", "fillRect is slow", "requestAnimationFrame is wrong", "CSS"], 0, ["Correct.", "No.", "No.", "No."]),
 Q("m20-03", "m", "Web Workers", "Can a worker change the DOM?", ["Yes", "No: it sends results back with postMessage"], 1, ["Workers have no DOM.", "Correct."]),
 Q("m20-04", "m", "Web Workers", "What happens to a transferred ArrayBuffer on the sending side?", ["Nothing", "Its byteLength becomes 0", "It is copied", "It throws"], 1, ["It moves.", "Correct.", "Transfers do not copy.", "No."]),
 Q("m20-05", "m", "Files", "Where are files chosen in an input?", ["input.value", "input.files", "document.files", "input.text"], 1, ["A fake path.", "Correct.", "No.", "No."]),
 Q("m20-06", "m", "Offline", "Which strategy suits frequently changing data?", ["Cache only", "Cache first", "Network first", "Never cache"], 2, ["Stale.", "Stale.", "Correct.", "No offline support."]),
 Q("m20-07", "m", "Offline", "Why cache only responses with res.ok?", ["Errors would be served from the cache later", "It is faster", "Required by the API", "No reason"], 0, ["Correct.", "No.", "No.", "There is."]),
 Q("m20-08", "m", "Browser apps", "How do you stop old search results from replacing new ones?", ["Debounce only", "Abort the previous request", "Use innerHTML", "Use setInterval"], 1, ["Not enough on its own.", "Correct.", "No.", "No."]),
]
p20 = practical_task("A debounced, cancellable search",
 ["Write `debounce(fn, ms)`.", "Write async `search(term)` that cancels any previous search with an AbortController, fetches `https://api.example.com/products?q=<term>` (encoded), writes the product names joined by `, ` into `#results`, and ignores AbortErrors.", "Run the demo: only the last term should produce results. Press **Run Code and Tests**."],
 '// write debounce and search here\n\nconst run = debounce(search, 50);\nrun("l"); run("la"); run("lamp");\nawait new Promise((r) => setTimeout(r, 200));\nconsole.log(document.querySelector("#results").textContent);\n',
 [{"name": "Shows the last search", "kind": "output", "expect": ["Desk lamp"]}, {"name": "Cancels the earlier search", "kind": "value", "expr": "Promise.all([search(\"pen\"), search(\"mug\")]).then(() => document.querySelector(\"#results\").textContent)", "expect": "Camping mug"}],
 'function debounce(fn, ms) {\n  let timer;\n  return (...args) => { clearTimeout(timer); timer = setTimeout(() => fn(...args), ms); };\n}\nlet controller;\nasync function search(term) {\n  controller?.abort();\n  controller = new AbortController();\n  try {\n    const res = await fetch("https://api.example.com/products?q=" + encodeURIComponent(term), { signal: controller.signal });\n    const list = await res.json();\n    document.querySelector("#results").textContent = list.map((p) => p.name).join(", ");\n  } catch (e) {\n    if (e.name !== "AbortError") throw e;\n  }\n}\n\nconst run = debounce(search, 50);\nrun("l"); run("la"); run("lamp");\nawait new Promise((r) => setTimeout(r, 200));\nconsole.log(document.querySelector("#results").textContent);\n',
 env="dom", html='<input id="q" aria-label="Search">\n<p id="results"></p>\n')

def A(n, first, desc, qs, prac):
    return {"id": "assessment-module-%d" % n, "slug": "module-%d-mastery" % n, "kind": "mastery", "module": "M%d" % n, "title": "Module %d mastery assessment" % n,
            "description": "Eight questions and a practical task covering Lessons %d to %d: %s." % (first, first + 4, desc), "passMark": 80, "questions": qs, "practical": prac}

ASSESS4 = [
 A(16, 76, "synchronous and asynchronous code, callbacks and timers, promises, async/await and the event loop", m16, p16),
 A(17, 81, "HTTP fundamentals, fetch and JSON, query parameters and headers, POST requests, and failures, cancellation and retries", m17, p17),
 A(18, 86, "prototypes, classes, private fields, composition versus inheritance, and iterators and generators", m18, p18),
 A(19, 91, "ES modules, organizing multi-file applications, dependency management, design patterns and services, and refactoring", m19, p19),
 A(20, 96, "canvas, Web Workers, the File and Blob APIs, service workers and offline apps, and robust browser applications", m20, p20),
]
