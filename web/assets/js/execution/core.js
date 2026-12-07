/*
 * JavaScript Professional Engineering Academy: shared execution and assessment core.
 *
 * One canonical file used in three places:
 *   1. Inside a dedicated Web Worker (the runner page turns JSPA_CORE_FACTORY into a blob worker).
 *   2. Inside the sandboxed DOM preview iframe (called directly).
 *   3. In Node.js by the repository's validation and test scripts (loaded with the vm module).
 *
 * It formats console output, runs prepared learner code with a replaced console, runs the
 * assessment tests in the same scope as the learner code and reports results.
 * It does NOT provide security by itself: callers must run it inside a Worker or a
 * sandboxed iframe whose origin is opaque.
 */
function JSPA_CORE_FACTORY(scope) {
  "use strict";
  const MAX_OUTPUT = 400;          // console lines kept per run
  const MAX_TRACE = 1500;          // visualizer steps kept per run
  const now = () => (scope.performance && scope.performance.now ? scope.performance.now() : Date.now());

  // ---------- value formatting (console-style, deterministic) ----------
  function fmt(v, depth, seen, top) {
    depth = depth || 0; seen = seen || new Set();
    const t = typeof v;
    if (t === "string") return top ? v : JSON.stringify(v);
    if (t === "number") return Object.is(v, -0) ? "-0" : String(v);
    if (t === "bigint") return String(v) + "n";
    if (t === "boolean" || v === undefined || v === null) return String(v);
    if (t === "symbol") return v.toString();
    if (t === "function") {
      if (/^class[\s{]/.test(Function.prototype.toString.call(v))) return "[class " + (v.name || "(anonymous)") + "]";
      return "[Function " + (v.name || "(anonymous)") + "]";
    }
    if (seen.has(v)) return "[Circular]";
    if (v instanceof Error) return (v.name || "Error") + ": " + v.message;
    if (v instanceof Date) return isNaN(v) ? "Invalid Date" : v.toISOString();
    if (v instanceof RegExp) return String(v);
    if (typeof Promise !== "undefined" && v instanceof Promise) return "Promise {…}";
    if (depth > 3) return Array.isArray(v) ? "[Array]" : "[Object]";
    seen.add(v);
    try {
      if (Array.isArray(v)) {
        const items = v.slice(0, 100).map((x) => fmt(x, depth + 1, seen));
        if (v.length > 100) items.push("… " + (v.length - 100) + " more");
        return "[" + items.join(", ") + "]";
      }
      if (v instanceof Map) return "Map(" + v.size + ") {" + [...v].slice(0, 50).map(([k, x]) => fmt(k, depth + 1, seen) + " => " + fmt(x, depth + 1, seen)).join(", ") + "}";
      if (v instanceof Set) return "Set(" + v.size + ") {" + [...v].slice(0, 50).map((x) => fmt(x, depth + 1, seen)).join(", ") + "}";
      if (typeof Node !== "undefined" && v instanceof Node) {
        if (v.nodeType === 1) return "<" + v.tagName.toLowerCase() + (v.id ? "#" + v.id : "") + (v.className && typeof v.className === "string" ? "." + v.className.trim().split(/\s+/).join(".") : "") + ">";
        return "#" + (v.nodeName || "node").replace(/^#/, "");
      }
      const proto = Object.getPrototypeOf(v);
      const name = proto && proto !== Object.prototype && proto.constructor && proto.constructor.name ? proto.constructor.name + " " : (proto === null ? "[Object: null prototype] " : "");
      const keys = Object.keys(v);
      const parts = keys.slice(0, 60).map((k) => (/^[A-Za-z_$][\w$]*$/.test(k) ? k : JSON.stringify(k)) + ": " + fmt(v[k], depth + 1, seen));
      if (keys.length > 60) parts.push("… " + (keys.length - 60) + " more");
      return name + "{" + parts.join(", ") + "}";
    } finally { seen.delete(v); }
  }
  const format = (v) => fmt(v, 0, new Set(), true);
  const formatArgs = (args) => args.map((a) => format(a)).join(" ");
  function typeLabel(v) {
    if (v === null) return "null";
    if (Array.isArray(v)) return "array";
    if (v instanceof Map) return "Map"; if (v instanceof Set) return "Set";
    if (typeof v === "function") return "function";
    return typeof v;
  }

  // ---------- deep equality (for assessments) ----------
  function deepEqual(a, b, seen) {
    if (Object.is(a, b)) return true;
    if (typeof a === "number" && typeof b === "number") return Math.abs(a - b) < 1e-9;
    if (typeof a !== "object" || typeof b !== "object" || !a || !b) return false;
    seen = seen || new Map();
    if (seen.get(a) === b) return true; seen.set(a, b);
    if (Array.isArray(a) !== Array.isArray(b)) return false;
    if (a instanceof Map || b instanceof Map) {
      if (!(a instanceof Map && b instanceof Map) || a.size !== b.size) return false;
      for (const [k, v] of a) if (!b.has(k) || !deepEqual(v, b.get(k), seen)) return false; return true;
    }
    if (a instanceof Set || b instanceof Set) {
      if (!(a instanceof Set && b instanceof Set) || a.size !== b.size) return false;
      for (const v of a) if (!b.has(v)) return false; return true;
    }
    if (a instanceof Date && b instanceof Date) return a.getTime() === b.getTime();
    const ka = Object.keys(a), kb = Object.keys(b);
    if (ka.length !== kb.length) return false;
    for (const k of ka) if (!Object.prototype.hasOwnProperty.call(b, k) || !deepEqual(a[k], b[k], seen)) return false;
    return true;
  }

  // ---------- console replacement ----------
  function makeConsole(out, onLine) {
    let indent = 0; const counts = {}; const timers = {};
    const push = (level, text) => {
      if (out.length >= MAX_OUTPUT) { if (out.length === MAX_OUTPUT) out.push({ level: "system", text: "Output limit reached (" + MAX_OUTPUT + " lines). Further output was not shown." }); return; }
      const line = { level, text: "  ".repeat(indent) + text };
      out.push(line); if (onLine) onLine(line);
    };
    const c = {
      log: (...a) => push("log", formatArgs(a)), info: (...a) => push("info", formatArgs(a)), debug: (...a) => push("log", formatArgs(a)),
      warn: (...a) => push("warn", formatArgs(a)), error: (...a) => push("error", formatArgs(a)), dir: (v) => push("log", fmt(v, 0, new Set(), false)),
      table: (data) => {
        if (!data || typeof data !== "object") return push("log", format(data));
        const rows = Object.keys(data); const cols = [];
        rows.forEach((r) => { const v = data[r]; if (v && typeof v === "object") Object.keys(v).forEach((k) => { if (!cols.includes(k)) cols.push(k); }); });
        const head = ["(index)"].concat(cols.length ? cols : ["Values"]);
        const body = rows.map((r) => { const v = data[r]; return [r].concat(cols.length ? cols.map((k) => (v && typeof v === "object" && k in v ? fmt(v[k], 1, new Set()) : "")) : [fmt(v, 1, new Set())]); });
        const w = head.map((h, i) => Math.max(String(h).length, ...body.map((b) => String(b[i]).length)));
        const line = (cells) => "│ " + cells.map((x, i) => String(x).padEnd(w[i])).join(" │ ") + " │";
        push("log", [line(head), "├─" + w.map((n) => "─".repeat(n)).join("─┼─") + "─┤"].concat(body.map(line)).join("\n"));
      },
      group: (...a) => { if (a.length) push("log", formatArgs(a)); indent++; }, groupCollapsed: (...a) => { if (a.length) push("log", formatArgs(a)); indent++; },
      groupEnd: () => { indent = Math.max(0, indent - 1); },
      count: (l) => { l = l === undefined ? "default" : String(l); counts[l] = (counts[l] || 0) + 1; push("log", l + ": " + counts[l]); },
      countReset: (l) => { counts[l === undefined ? "default" : String(l)] = 0; },
      assert: (cond, ...a) => { if (!cond) push("error", "Assertion failed" + (a.length ? ": " + formatArgs(a) : "")); },
      time: (l) => { timers[l === undefined ? "default" : String(l)] = now(); },
      timeEnd: (l) => { l = l === undefined ? "default" : String(l); if (l in timers) { push("log", l + ": " + (now() - timers[l]).toFixed(1) + " ms (timing varies by device)"); delete timers[l]; } },
      clear: () => { out.length = 0; push("system", "Console was cleared"); },
    };
    return c;
  }

  // ---------- error description ----------
  const OFFSET = 3; // lines added by the AsyncFunction header plus the wrapper line
  function describeError(e, offset) {
    if (!e || typeof e !== "object") return { name: "Thrown value", message: "The code threw a value that is not an Error object: " + format(e), line: null };
    let line = null, col = null;
    const m = String(e.stack || "").match(/<anonymous>:(\d+):(\d+)/);
    if (m) { line = Number(m[1]) - (offset == null ? OFFSET : offset); col = Number(m[2]); if (line < 1) line = null; }
    return { name: e.name || "Error", message: String(e.message), line, col };
  }

  // ---------- practice API (Level 4 networking lessons) ----------
  // fetch() to https://api.example.com is answered here with fictional data, so network lessons run the same way
  // everywhere (worker, page preview, Node validation) and never reach the internet. Other hosts are refused with
  // an explanation; downloaded files use the browser's real fetch. State (orders, todos, flaky counters) resets per run.
  const API = "https://api.example.com";
  const NET = { installed: false, state: null };
  function netState() {
    return {
      orders: 1000, todoId: 3, flaky: {},
      todos: [{ id: 1, title: "Read the fetch chapter", done: true }, { id: 2, title: "Build the weather widget", done: false }, { id: 3, title: "Write retry tests", done: false }],
    };
  }
  const PRODUCTS = [
    { id: 1, name: "Desk lamp", price: 24.99, category: "home", stock: 12 },
    { id: 2, name: "Notebook", price: 4.5, category: "office", stock: 40 },
    { id: 3, name: "Water bottle", price: 12, category: "outdoor", stock: 0 },
    { id: 4, name: "Gel pens", price: 3.25, category: "office", stock: 25 },
    { id: 5, name: "Camping mug", price: 9.75, category: "outdoor", stock: 7 },
    { id: 6, name: "Plant pot", price: 15, category: "home", stock: 3 },
  ];
  const USERS = [
    { id: 1, name: "Ada Park", email: "ada@example.com", role: "admin" },
    { id: 2, name: "Ben Ito", email: "ben@example.com", role: "editor" },
    { id: 3, name: "Cy Moreau", email: "cy@example.com", role: "viewer" },
  ];
  const WEATHER = { toronto: { city: "Toronto", tempC: 4, condition: "Cloudy" }, lisbon: { city: "Lisbon", tempC: 19, condition: "Sunny" }, oslo: { city: "Oslo", tempC: -3, condition: "Snow" } };
  const STATUS_TEXT = { 200: "OK", 201: "Created", 204: "No Content", 400: "Bad Request", 401: "Unauthorized", 403: "Forbidden", 404: "Not Found", 405: "Method Not Allowed", 415: "Unsupported Media Type", 422: "Unprocessable Content", 429: "Too Many Requests", 500: "Internal Server Error", 503: "Service Unavailable" };
  function abortError(signal) {
    if (signal && signal.reason !== undefined) return signal.reason;
    try { return new DOMException("This operation was aborted", "AbortError"); } catch (e) { const x = new Error("This operation was aborted"); x.name = "AbortError"; return x; }
  }
  function route(method, url, headers, body) {
    const p = url.pathname.replace(/\/+$/, "") || "/";
    const q = url.searchParams;
    const json = (status, data, extra) => ({ status, body: data === undefined ? null : JSON.stringify(data), type: "application/json", headers: extra || {} });
    const parts = p.split("/").filter(Boolean);
    const S = NET.state;
    const parseBody = () => {
      const ct = headers.get("content-type") || "";
      if (ct.includes("application/json")) { try { return { ok: true, value: JSON.parse(body || "null") }; } catch (e) { return { ok: false, error: "The body is not valid JSON." }; } }
      if (ct.includes("application/x-www-form-urlencoded")) return { ok: true, value: Object.fromEntries(new URLSearchParams(body || "")) };
      return { ok: false, unsupported: true, error: "Send JSON with the header Content-Type: application/json." };
    };
    if (parts[0] === "products") {
      if (method !== "GET") return json(405, { error: "Products are read-only." });
      if (parts[1]) { const item = PRODUCTS.find((x) => String(x.id) === parts[1]); return item ? json(200, item) : json(404, { error: "Product " + parts[1] + " not found" }); }
      let list = PRODUCTS.slice();
      if (q.get("category")) list = list.filter((x) => x.category === q.get("category"));
      if (q.get("q")) list = list.filter((x) => x.name.toLowerCase().includes(q.get("q").toLowerCase()));
      if (q.get("maxPrice")) list = list.filter((x) => x.price <= Number(q.get("maxPrice")));
      if (q.get("inStock") === "true") list = list.filter((x) => x.stock > 0);
      if (q.get("sort") === "price") list.sort((a, b) => a.price - b.price);
      const total = list.length;
      if (q.get("limit")) { const limit = Math.max(1, Number(q.get("limit")) || 1), page = Math.max(1, Number(q.get("page")) || 1); list = list.slice((page - 1) * limit, page * limit); }
      return json(200, list, { "X-Total-Count": String(total) });
    }
    if (parts[0] === "users") {
      if (parts[1]) { const u = USERS.find((x) => String(x.id) === parts[1]); return u ? json(200, u) : json(404, { error: "User " + parts[1] + " not found" }); }
      return json(200, USERS);
    }
    if (parts[0] === "weather") {
      const city = (q.get("city") || "").trim();
      if (!city) return json(400, { error: "The city parameter is required." });
      const w = WEATHER[city.toLowerCase()];
      return w ? json(200, Object.assign({}, w, { units: q.get("units") === "f" ? "F" : "C", temp: q.get("units") === "f" ? Math.round(w.tempC * 9 / 5 + 32) : w.tempC })) : json(404, { error: "No weather for " + city });
    }
    if (parts[0] === "orders") {
      if (method !== "POST") return json(405, { error: "Use POST to create an order." });
      const b = parseBody();
      if (!b.ok) return json(b.unsupported ? 415 : 400, { error: b.error });
      const items = b.value && b.value.items;
      if (!Array.isArray(items) || items.length === 0) return json(422, { error: "An order needs at least one item." });
      let total = 0;
      for (const it of items) {
        const prod = PRODUCTS.find((x) => x.id === it.id);
        if (!prod) return json(422, { error: "Unknown product " + it.id });
        if (!Number.isInteger(it.qty) || it.qty < 1) return json(422, { error: "Quantity must be a whole number of at least 1." });
        total += prod.price * it.qty;
      }
      const id = "ord-" + ++S.orders;
      return json(201, { id, items, total: Math.round(total * 100) / 100, status: "received" }, { Location: "/orders/" + id });
    }
    if (parts[0] === "feedback") {
      if (method !== "POST") return json(405, { error: "Use POST to send feedback." });
      const b = parseBody();
      if (!b.ok) return json(b.unsupported ? 415 : 400, { error: b.error });
      const v = b.value || {};
      const errors = {};
      if (!v.name || !String(v.name).trim()) errors.name = "Name is required.";
      if (!v.message || String(v.message).trim().length < 10) errors.message = "Message must be at least 10 characters.";
      if (Object.keys(errors).length) return json(422, { error: "Please fix the highlighted fields.", errors });
      return json(201, { received: true, name: String(v.name).trim() });
    }
    if (parts[0] === "todos") {
      const id = parts[1] ? Number(parts[1]) : null;
      const found = id === null ? null : S.todos.find((t) => t.id === id);
      if (id !== null && !found) return json(404, { error: "Todo " + parts[1] + " not found" });
      if (method === "GET") return json(200, id === null ? S.todos : found);
      if (method === "DELETE" && found) { S.todos = S.todos.filter((t) => t !== found); return { status: 204, body: null, type: null, headers: {} }; }
      const b = parseBody();
      if (!b.ok) return json(b.unsupported ? 415 : 400, { error: b.error });
      if (method === "POST" && id === null) {
        const title = b.value && typeof b.value.title === "string" ? b.value.title.trim() : "";
        if (!title) return json(422, { error: "A todo needs a title." });
        const t = { id: ++S.todoId, title, done: false }; S.todos.push(t); return json(201, t, { Location: "/todos/" + t.id });
      }
      if ((method === "PATCH" || method === "PUT") && found) { Object.assign(found, b.value || {}, { id: found.id }); return json(200, found); }
      return json(405, { error: method + " is not supported here." });
    }
    if (parts[0] === "echo") {
      const h = {}; headers.forEach((v, k) => { h[k] = v; });
      return json(200, { method, path: p, query: Object.fromEntries(q), headers: h, body: body || null });
    }
    if (parts[0] === "profile") {
      if ((headers.get("authorization") || "") !== "Bearer demo-token") return json(401, { error: "Sign in required. Send the header Authorization: Bearer demo-token (a fictional practice token)." });
      return json(200, { id: 1, name: "Ada Park", plan: "Pro" });
    }
    if (parts[0] === "status" && parts[1]) { const code = Number(parts[1]); if (code >= 200 && code <= 599) return json(code, code === 204 ? undefined : { status: code, message: STATUS_TEXT[code] || "Status " + code }); }
    if (parts[0] === "slow") return Object.assign(json(200, { ok: true, waited: Math.min(Number(q.get("ms")) || 1000, 4000) }), { wait: Math.min(Number(q.get("ms")) || 1000, 4000) });
    if (parts[0] === "flaky") {
      const key = q.get("key") || "default", fails = Number(q.get("fails") ?? 2);
      S.flaky[key] = (S.flaky[key] || 0) + 1;
      return S.flaky[key] <= fails ? json(503, { error: "Temporarily unavailable, try again", attempt: S.flaky[key] }, { "Retry-After": "1" }) : json(200, { ok: true, attempt: S.flaky[key] });
    }
    if (parts[0] === "text") return { status: 200, body: "Hello from the practice API", type: "text/plain", headers: {} };
    if (parts[0] === "broken-json") return { status: 200, body: "{\"name\": \"Lamp\", price: }", type: "application/json", headers: {} };
    if (parts[0] === "network-error") return { fail: true };
    return json(404, { error: "No such endpoint: " + p });
  }
  // requestAnimationFrame callbacks and Web Worker replies keep a run open (until the settle deadline) like timers do.
  const TRACK = { state: { raf: new Set(), workers: 0 }, installed: false };
  function installTracking() {
    TRACK.state = { raf: new Set(), workers: 0 };
    if (TRACK.installed) return;
    TRACK.installed = true;
    if (typeof scope.requestAnimationFrame === "function") {
      const realRaf = scope.requestAnimationFrame.bind(scope), realCancel = scope.cancelAnimationFrame.bind(scope);
      scope.requestAnimationFrame = function requestAnimationFrame(fn) {
        const st = TRACK.state;
        const id = realRaf((t) => { st.raf.delete(id); fn(t); });
        st.raf.add(id);
        return id;
      };
      scope.cancelAnimationFrame = function cancelAnimationFrame(id) { TRACK.state.raf.delete(id); realCancel(id); };
    }
    if (typeof scope.Worker === "function") {
      const RealWorker = scope.Worker;
      scope.Worker = class Worker extends RealWorker {
        constructor(...args) {
          super(...args);
          const st = TRACK.state;
          let waiting = 0;
          const done = (n) => { const k = Math.min(n, waiting); waiting -= k; st.workers -= k; };
          this.__jspaDone = done;
          this.__jspaWait = () => { waiting++; st.workers++; };
          super.addEventListener("message", () => done(1));
          super.addEventListener("error", () => done(Infinity));
        }
        postMessage(...args) { this.__jspaWait(); return super.postMessage(...args); }
        terminate() { this.__jspaDone(Infinity); return super.terminate(); }
      };
    }
  }
  const trackedPending = () => TRACK.state.raf.size + TRACK.state.workers;
  function installNet() {
    installTracking();
    NET.state = netState();
    if (NET.installed || typeof scope.Response !== "function" || typeof scope.Headers !== "function") return;
    NET.installed = true;
    const realFetch = typeof scope.fetch === "function" ? scope.fetch.bind(scope) : null;
    const realSet = scope.setTimeout.bind(scope), realClear = scope.clearTimeout.bind(scope);
    scope.__jspaRealFetch = realFetch;
    scope.fetch = async function fetch(input, init) {
      init = init || {};
      let urlText = input, method = init.method, headers = init.headers, body = init.body, signal = init.signal;
      if (scope.Request && input instanceof scope.Request) {
        urlText = input.url; method = method || input.method; headers = headers || input.headers; signal = signal || input.signal;
        if (body === undefined && input.method !== "GET" && input.method !== "HEAD") body = await input.clone().text();
      }
      let url;
      try { url = new URL(String(urlText), API + "/"); } catch (e) { throw new TypeError("Failed to fetch: \"" + urlText + "\" is not a valid URL."); }
      if ((url.protocol === "blob:" || url.protocol === "data:") && realFetch) return realFetch(input, init);
      if (url.origin !== API) throw new TypeError("Failed to fetch " + url.href + ": the academy's code runner only connects to the practice API at " + API + ". Download the example to call other APIs from your own browser.");
      method = String(method || "GET").toUpperCase();
      const h = new scope.Headers(headers || {});
      if (body != null && typeof body !== "string") {
        if (scope.URLSearchParams && body instanceof scope.URLSearchParams) { if (!h.has("content-type")) h.set("content-type", "application/x-www-form-urlencoded;charset=UTF-8"); body = body.toString(); }
        else if (scope.FormData && body instanceof scope.FormData) { if (!h.has("content-type")) h.set("content-type", "application/x-www-form-urlencoded"); body = new URLSearchParams([...body].filter((e) => typeof e[1] === "string")).toString(); }
        else if (scope.Blob && body instanceof scope.Blob) body = await body.text();
        else body = String(body);
      } else if (typeof body === "string" && !h.has("content-type")) h.set("content-type", "text/plain;charset=UTF-8");
      if ((method === "GET" || method === "HEAD") && body != null) throw new TypeError("Failed to execute 'fetch': Request with GET/HEAD method cannot have body.");
      if (signal && signal.aborted) throw abortError(signal);
      const res = route(method, url, h, body == null ? null : body);
      const wait = url.searchParams.has("delay") ? Math.min(Number(url.searchParams.get("delay")) || 0, 4000) : (res.wait || 20);
      scope.__jspaBusy = (scope.__jspaBusy || 0) + 1;
      try {
        await new Promise((resolve, reject) => {
          const t = realSet(resolve, wait);
          if (signal) signal.addEventListener("abort", () => { realClear(t); reject(abortError(signal)); }, { once: true });
        });
      } finally { scope.__jspaBusy--; }
      if (res.fail) throw new TypeError("Failed to fetch");
      const rh = new scope.Headers(res.headers);
      if (res.type) rh.set("content-type", res.type + (res.type.startsWith("text/") || res.type.endsWith("json") ? "; charset=utf-8" : ""));
      const response = new scope.Response(res.status === 204 || method === "HEAD" ? null : res.body, { status: res.status, statusText: STATUS_TEXT[res.status] || "", headers: rh });
      try { Object.defineProperty(response, "url", { value: url.href }); } catch (e) { /* read-only in some engines */ }
      return response;
    };
  }

  // ---------- run ----------
  const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
  function compileTests(tests) {
    // Tests are authored by the academy (trusted), but run inside the same sandbox as learner code.
    return (tests || []).map((t, i) => {
      if (t.kind === "value" || t.kind === "throws") return "__jspa.t[" + i + "] = async () => (" + t.expr + ");";
      if (t.kind === "check") return "__jspa.t[" + i + "] = async () => {" + t.code + "\n};";
      return "";
    }).join("\n");
  }

  async function execute(req, env) {
    // req: { code (already prepared by JSPAInstrument), tests, settleMs, traceEnabled }
    env = env || {};
    installNet();
    const out = [], trace = [], stack = [];
    const started = now();
    const con = makeConsole(out, env.onLine);
    try { scope.__jspaConsole = con; } catch (e) { /* the sandbox shims (form guard) print through the run's console */ }
    let pendingTimers = 0; const timerIds = new Set();
    const realSetTimeout = scope.setTimeout.bind(scope), realClearTimeout = scope.clearTimeout.bind(scope);
    const realSetInterval = scope.setInterval.bind(scope), realClearInterval = scope.clearInterval.bind(scope);
    const timerApi = {
      setTimeout: (fn, ms, ...args) => { pendingTimers++; const id = realSetTimeout(() => { timerIds.delete(id); pendingTimers--; try { typeof fn === "function" ? fn(...args) : null; } catch (e) { record(e); } }, ms); timerIds.add(id); return id; },
      clearTimeout: (id) => { if (timerIds.has(id)) { timerIds.delete(id); pendingTimers--; } realClearTimeout(id); },
      setInterval: (fn, ms, ...args) => { pendingTimers++; const id = realSetInterval(() => { try { fn(...args); } catch (e) { record(e); } }, Math.max(ms || 0, 4)); timerIds.add(id); return id; },
      clearInterval: (id) => { if (timerIds.has(id)) { timerIds.delete(id); pendingTimers--; } realClearInterval(id); },
    };
    const lateErrors = [];
    NET.onRejection = (reason) => { const d = describeError(reason); con.error("Uncaught (in promise) " + d.name + ": " + d.message); };
    function record(e) { const d = describeError(e); lateErrors.push(d); con.error("Uncaught " + d.name + ": " + d.message); }
    const api = {
      t: [], loops: 0, maxLoops: req.maxLoops || 2000000, source: req.source || "", inspect: null,
      loopLimit(line) { const e = new RangeError("Loop limit reached near line " + line + ". The academy stopped a loop that ran " + this.maxLoops.toLocaleString("en-US") + " times; it may be infinite."); e.jspaLoopLine = line; throw e; },
      step(line, scopesFn) {
        if (!req.traceEnabled || trace.length >= MAX_TRACE) return;
        const scopes = [];
        try {
          for (const s of scopesFn()) {
            const vars = [];
            for (const k of Object.keys(s.v)) {
              let val, type;
              try { const x = s.v[k]; val = fmt(x, 1, new Set(), false); type = typeLabel(x); } catch (e) { val = "not initialized yet (temporal dead zone)"; type = "tdz"; }
              vars.push({ name: k, value: val, type });
            }
            scopes.push({ name: s.n, vars });
          }
        } catch (e) { /* snapshot failures are ignored */ }
        trace.push({ line, stack: stack.slice(), scopes, out: out.length });
      },
      enter(name, line) { stack.push(name + " (line " + line + ")"); if (stack.length > 2000) { stack.length = 0; throw new RangeError("Maximum call stack size exceeded (academy limit: 2000 nested calls)."); } },
      exit() { stack.pop(); },
    };
    if (env.onApi) env.onApi(api);
    const result = { ok: true, output: out, error: null, tests: [], ms: 0, trace: null };
    const tests = req.tests || [];
    let testsRan = false;
    api.__runTests = async () => { testsRan = true; result.tests = await runTests(tests, api, out); };
    let fn;
    try {
      // Test thunks are compiled into the learner function scope so they can see learner bindings.
      fn = new AsyncFunction("console", "__jspa", "setTimeout", "clearTimeout", "setInterval", "clearInterval",
        '"use strict"; try {\n' + req.code + "\n;" + compileTests(tests) + "\nawait __jspa.__runTests(__jspa);\n} finally { }");
    } catch (e) {
      result.ok = false; result.error = describeError(e); result.error.phase = "syntax";
      result.ms = now() - started; return result;
    }
    try {
      await fn(con, api, timerApi.setTimeout, timerApi.clearTimeout, timerApi.setInterval, timerApi.clearInterval);
      const settle = req.settleMs == null ? 1500 : req.settleMs;
      const deadline = now() + settle;
      // scope.__jspaBusy is raised by sandbox stand-ins (such as the IndexedDB shim) while they have callbacks queued.
      while ((pendingTimers > 0 || (scope.__jspaBusy || 0) > 0 || trackedPending() > 0) && now() < deadline) await new Promise((r) => realSetTimeout(r, 10));
      if (pendingTimers > 0) { timerIds.forEach((id) => { realClearTimeout(id); realClearInterval(id); }); out.push({ level: "system", text: "Stopped " + pendingTimers + " timer(s) still running after " + settle + " ms." }); }
    } catch (e) {
      result.ok = false; result.error = describeError(e);
      if (e && e.jspaLoopLine) { result.error.line = e.jspaLoopLine; result.error.loopLimit = true; }
      con.error("Uncaught " + result.error.name + ": " + result.error.message);
    }
    if (lateErrors.length && !result.error) { result.ok = false; result.error = lateErrors[0]; }
    if (tests.length && !testsRan) {
      result.tests = tests.map((t) => ({ name: t.name, pass: false, hidden: !!t.hidden, expected: describeExpected(t), actual: "Not run: the code stopped with an error before the tests could run.", explain: t.explain || "" }));
    } else if (tests.length) {
      // output tests are evaluated after timers settle so late console lines count
      result.tests = result.tests.map((r, i) => tests[i].kind === "output" ? Object.assign(r, checkOutput(tests[i], out)) : r);
      if (result.error) result.tests = result.tests.map((r) => r.kind === "noError" ? Object.assign(r, { pass: false, actual: result.error.name + ": " + result.error.message }) : r);
    }
    if (req.traceEnabled) result.trace = trace;
    result.ms = Math.round((now() - started) * 10) / 10;
    return result;
  }

  function describeExpected(t) {
    if (t.kind === "output") return (t.match === "contains" ? "Output contains: " : t.match === "includes" ? "Output includes, in order: " : "Output: ") + (t.expect || []).map((e, i) => (t.levels && t.levels[i] && t.levels[i] !== "log" ? "[" + t.levels[i] + "] " : "") + e).join(" ⏎ ");
    if (t.kind === "value") return t.expr + " → " + format(t.expect);
    if (t.kind === "throws") return t.expr + " throws " + (t.errorName || "an error");
    if (t.kind === "noError") return "The code runs without an uncaught error";
    return t.expectText || "Check passes";
  }

  function checkOutput(t, out) {
    const kept = out.filter((l) => l.level !== "system");
    const lines = kept.map((l) => l.text.trim());
    const exp = (t.expect || []).map(String);
    let pass;
    if (t.levels) {
      const lv = kept.map((l) => l.level);
      const ok = lines.length === exp.length && lines.every((l, i) => l === exp[i]) && t.levels.every((x, i) => lv[i] === x);
      return { pass: ok, actual: kept.length ? kept.map((l) => (l.level !== "log" ? "[" + l.level + "] " : "") + l.text.trim()).join(" ⏎ ") : "(no output)" };
    }
    if (t.match === "contains") pass = exp.every((e) => lines.some((l) => l.includes(e)));
    else if (t.match === "includes") { let i = 0; for (const l of lines) if (i < exp.length && l === exp[i]) i++; pass = i === exp.length; }
    else pass = lines.length === exp.length && lines.every((l, i) => l === exp[i]);
    return { pass, actual: lines.length ? lines.join(" ⏎ ") : "(no output)" };
  }

  async function runTests(tests, api, out) {
    const res = [];
    for (let i = 0; i < tests.length; i++) {
      const t = tests[i]; const t0 = now();
      const r = { name: t.name, kind: t.kind, hidden: !!t.hidden, expected: describeExpected(t), actual: "", pass: false, explain: t.explain || "" };
      try {
        if (t.kind === "output") { Object.assign(r, checkOutput(t, out)); }
        else if (t.kind === "noError") { r.pass = true; r.actual = "No uncaught error"; }
        else if (t.kind === "value") { const v = await api.t[i](); r.actual = format(v); r.pass = deepEqual(v, t.expect); }
        else if (t.kind === "check") { const v = await api.t[i](); r.pass = !!v; r.actual = r.pass ? "Check passed" : (t.failText || "Check failed"); }
        else if (t.kind === "throws") {
          try { const v = await api.t[i](); r.actual = "No error was thrown (returned " + format(v) + ")"; }
          catch (e) { r.actual = "Threw " + (e && e.name) + ": " + (e && e.message); r.pass = !t.errorName || (e && e.name === t.errorName); }
        }
      } catch (e) { const d = describeError(e); r.actual = "Error while testing: " + d.name + ": " + d.message; r.pass = false; }
      r.ms = Math.round((now() - t0) * 10) / 10;
      res.push(r);
    }
    return res;
  }

  function listen() {
    // In the worker, report promises that reject with nobody handling them, as browser consoles do.
    scope.addEventListener("unhandledrejection", (ev) => { ev.preventDefault(); if (NET.onRejection) NET.onRejection(ev.reason); });
    scope.onmessage = async (ev) => {
      const msg = ev.data || {};
      if (msg.type !== "run") return;
      const res = await execute(msg.req, { onLine: null });
      scope.postMessage({ type: "result", id: msg.id, result: JSON.parse(JSON.stringify(res)) });
    };
    scope.postMessage({ type: "worker-ready" });
  }

  return { format, formatArgs, deepEqual, execute, describeError, checkOutput, listen, typeLabel };
}
if (typeof module !== "undefined" && module.exports) module.exports = JSPA_CORE_FACTORY;
