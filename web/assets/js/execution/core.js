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
      orders: 1000, todoId: 3, flaky: {}, aiCalls: 0,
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
    if (parts[0] === "ai" && parts[1] === "chat") {
      // A rule-based practice assistant: deterministic replies, not a real AI model.
      if (method !== "POST") return json(405, { error: "Use POST." });
      if ((headers.get("authorization") || "") !== "Bearer demo-ai-key") return json(401, { error: "Missing or invalid API key. Send Authorization: Bearer demo-ai-key" });
      const b = parseBody();
      if (!b.ok) return json(b.unsupported ? 415 : 400, { error: b.error });
      const msgs = b.value && Array.isArray(b.value.messages) ? b.value.messages : (b.value && typeof b.value.prompt === "string" ? [{ role: "user", content: b.value.prompt }] : null);
      const last = msgs && [...msgs].reverse().find((m) => m && m.role === "user" && typeof m.content === "string");
      if (!last || !last.content.trim()) return json(400, { error: "Send { prompt } or { messages: [{ role: \"user\", content }] }." });
      if (++S.aiCalls > 5) return json(429, { error: "Rate limit: 5 requests per run. Wait and retry." }, { "Retry-After": "1" });
      const text = last.content.trim();
      const m = /^(\w+)\s*:\s*([\s\S]*)$/.exec(text);
      const task = m ? m[1].toLowerCase() : "", input = m ? m[2].trim() : text;
      let reply;
      if (task === "summarize") reply = (input.match(/^[^.!?]*[.!?]?/) || [""])[0].trim();
      else if (task === "classify") reply = /\b(bad|slow|broken|hate|late|terrible|refund)\b/i.test(input) ? "negative" : /\b(good|great|love|excellent|fast|thanks|happy)\b/i.test(input) ? "positive" : "neutral";
      else if (task === "extract") reply = JSON.stringify({ emails: input.match(/[\w.+-]+@[\w-]+\.[\w.]+/g) || [], numbers: (input.match(/-?\d+(?:\.\d+)?/g) || []).map(Number) });
      else if (task === "code") reply = "function sum(list) {\n  let total = 0;\n  for (let i = 1; i < list.length; i++) total += list[i];\n  return total;\n}";
      else if (task === "tags") reply = "Tags: " + [...new Set((input.toLowerCase().match(/[a-z]{5,}/g) || []))].slice(0, 3).join(", ");
      else reply = "I am the academy's practice assistant. Start your prompt with summarize:, classify:, extract:, tags: or code:.";
      const words = (x) => (String(x).match(/\S+/g) || []).length;
      return json(200, { model: "practice-model-1", reply, usage: { promptTokens: msgs.reduce((n, x) => n + words(x.content || ""), 0), completionTokens: words(reply) } });
    }
    if (parts[0] === "network-error") return { fail: true };
    return json(404, { error: "No such endpoint: " + p });
  }
  // ---------- academy practice runtime (Levels 5–6) ----------
  // Small, deterministic stand-ins for Node.js and server-side APIs so those lessons run in the sandbox:
  // academy.fs (like node:fs/promises), academy.path, academy.process, academy.createServer (like node:http),
  // academy.db (a tiny SQL database), academy.assert, academy.tests and academy.fn (a mock function).
  function makeAcademy() {
    const log = (...a) => (scope.__jspaConsole || console).log(...a);
    const err = (...a) => (scope.__jspaConsole || console).error(...a);
    // path
    const norm = (p) => {
      const out = [];
      for (const seg of String(p).split("/")) { if (!seg || seg === ".") continue; if (seg === "..") out.pop(); else out.push(seg); }
      return out.join("/");
    };
    const path = {
      sep: "/",
      join: (...parts) => { const j = norm(parts.join("/")); return (String(parts[0] || "").startsWith("/") ? "/" : "") + (j || (String(parts[0] || "").startsWith("/") ? "" : ".")); },
      resolve: (...parts) => { let acc = "/project"; for (const p of parts) acc = String(p).startsWith("/") ? String(p) : acc + "/" + p; return "/" + norm(acc); },
      basename: (p, ext) => { const b = String(p).replace(/\/+$/, "").split("/").pop(); return ext && b.endsWith(ext) ? b.slice(0, -ext.length) : b; },
      dirname: (p) => { const s = String(p).replace(/\/+$/, ""); const i = s.lastIndexOf("/"); return i < 0 ? "." : i === 0 ? "/" : s.slice(0, i); },
      extname: (p) => { const b = path.basename(p); const i = b.lastIndexOf("."); return i > 0 ? b.slice(i) : ""; },
      parse: (p) => { const base = path.basename(p), ext = path.extname(p); return { root: String(p).startsWith("/") ? "/" : "", dir: path.dirname(p), base, ext, name: ext ? base.slice(0, -ext.length) : base }; },
    };
    // fs
    function fs(initial) {
      const files = new Map(), dirs = new Set([""]);
      let tick = 0;
      const stamp = () => new Date(Date.UTC(2026, 0, 1, 9, 0, tick++));
      const key = (p) => norm(String(p).replace(/^\/project(\/|$)/, ""));
      const parent = (k) => k.includes("/") ? k.slice(0, k.lastIndexOf("/")) : "";
      const addDirs = (k) => { let d = parent(k); while (d && !dirs.has(d)) { dirs.add(d); d = parent(d); } };
      const fail = (code, syscall, p) => {
        const text = { ENOENT: "no such file or directory", EEXIST: "file already exists", EISDIR: "illegal operation on a directory", ENOTDIR: "not a directory", ENOTEMPTY: "directory not empty" }[code];
        const e = new Error(code + ": " + text + ", " + syscall + " '" + p + "'"); e.code = code; e.syscall = syscall; e.path = String(p); return e;
      };
      for (const [p, text] of Object.entries(initial || {})) { const k = key(p); if (p.endsWith("/")) { dirs.add(k); addDirs(k + "/x"); } else { files.set(k, { text: String(text), mtime: stamp() }); addDirs(k); } }
      const later = (fn) => new Promise((resolve, reject) => { try { resolve(fn()); } catch (e) { reject(e); } });
      const api = {
        readFile: (p, enc) => later(() => {
          const k = key(p);
          if (dirs.has(k)) throw fail("EISDIR", "read", p);
          if (!files.has(k)) throw fail("ENOENT", "open", p);
          const t = files.get(k).text;
          return enc ? t : new TextEncoder().encode(t);
        }),
        writeFile: (p, data) => later(() => {
          const k = key(p);
          if (dirs.has(k)) throw fail("EISDIR", "open", p);
          if (!dirs.has(parent(k))) throw fail("ENOENT", "open", p);
          files.set(k, { text: typeof data === "string" ? data : String(data), mtime: stamp() });
        }),
        appendFile: (p, data) => later(() => {
          const k = key(p);
          if (!dirs.has(parent(k))) throw fail("ENOENT", "open", p);
          files.set(k, { text: (files.has(k) ? files.get(k).text : "") + String(data), mtime: stamp() });
        }),
        readdir: (p, opts) => later(() => {
          const k = key(p);
          if (files.has(k)) throw fail("ENOTDIR", "scandir", p);
          if (!dirs.has(k)) throw fail("ENOENT", "scandir", p);
          const pre = k ? k + "/" : "";
          const names = new Map();
          for (const f of files.keys()) if (f.startsWith(pre) && !f.slice(pre.length).includes("/")) names.set(f.slice(pre.length), "file");
          for (const d of dirs) if (d && d.startsWith(pre) && !d.slice(pre.length).includes("/")) names.set(d.slice(pre.length), "dir");
          const sorted = [...names.keys()].sort();
          return opts && opts.withFileTypes ? sorted.map((name) => ({ name, isFile: () => names.get(name) === "file", isDirectory: () => names.get(name) === "dir" })) : sorted;
        }),
        mkdir: (p, opts) => later(() => {
          const k = key(p);
          if (dirs.has(k) || files.has(k)) { if (opts && opts.recursive && dirs.has(k)) return undefined; throw fail("EEXIST", "mkdir", p); }
          if (!dirs.has(parent(k)) && !(opts && opts.recursive)) throw fail("ENOENT", "mkdir", p);
          dirs.add(k); addDirs(k);
          return opts && opts.recursive ? path.resolve(p) : undefined;
        }),
        stat: (p) => later(() => {
          const k = key(p);
          if (files.has(k)) { const f = files.get(k); return { size: new TextEncoder().encode(f.text).length, mtime: f.mtime, isFile: () => true, isDirectory: () => false }; }
          if (dirs.has(k)) return { size: 0, mtime: new Date(Date.UTC(2026, 0, 1)), isFile: () => false, isDirectory: () => true };
          throw fail("ENOENT", "stat", p);
        }),
        access: (p) => later(() => { const k = key(p); if (!files.has(k) && !dirs.has(k)) throw fail("ENOENT", "access", p); }),
        unlink: (p) => later(() => { const k = key(p); if (!files.has(k)) throw fail("ENOENT", "unlink", p); files.delete(k); }),
        rename: (a, b) => later(() => {
          const ka = key(a), kb = key(b);
          if (!files.has(ka)) throw fail("ENOENT", "rename", a);
          if (!dirs.has(parent(kb))) throw fail("ENOENT", "rename", b);
          files.set(kb, files.get(ka)); files.delete(ka);
        }),
        rm: (p, opts) => later(() => {
          const k = key(p);
          if (files.has(k)) { files.delete(k); return; }
          if (!dirs.has(k)) { if (opts && opts.force) return; throw fail("ENOENT", "rm", p); }
          const inside = [...files.keys()].some((f) => f.startsWith(k + "/")) || [...dirs].some((d) => d.startsWith(k + "/"));
          if (inside && !(opts && opts.recursive)) throw fail("ENOTEMPTY", "rm", p);
          for (const f of [...files.keys()]) if (f.startsWith(k + "/")) files.delete(f);
          for (const d of [...dirs]) if (d === k || d.startsWith(k + "/")) dirs.delete(d);
        }),
        tree() {
          const lines = [];
          const walk = (d, depth) => {
            const pre = d ? d + "/" : "";
            const kids = new Set();
            for (const f of files.keys()) if (f.startsWith(pre)) kids.add(f.slice(pre.length).split("/")[0]);
            for (const x of dirs) if (x && x.startsWith(pre)) kids.add(x.slice(pre.length).split("/")[0]);
            for (const name of [...kids].sort()) {
              const full = pre + name;
              const isDir = dirs.has(full);
              lines.push("  ".repeat(depth) + name + (isDir ? "/" : ""));
              if (isDir) walk(full, depth + 1);
            }
          };
          walk("", 0);
          return lines.join("\n");
        },
      };
      return api;
    }
    // process
    function proc(opts) {
      opts = opts || {};
      let pending = "";
      const stream = (fn) => ({ write(text) { pending += String(text); const parts = pending.split("\n"); pending = parts.pop(); for (const line of parts) fn(line); return true; } });
      return {
        argv: ["/usr/local/bin/node", "/project/" + (opts.script || "app.js"), ...(opts.args || [])],
        env: Object.assign({}, opts.env || {}),
        platform: "linux",
        version: "v22.11.0",
        exitCode: undefined,
        cwd: () => opts.cwd || "/project",
        stdout: stream(log),
        stderr: stream(err),
      };
    }
    // node:http style server
    function createServer(handler) {
      return {
        listening: false,
        listen(port, cb) { this.listening = true; this.port = port; if (cb) cb(); return this; },
        close(cb) { this.listening = false; if (cb) cb(); return this; },
        request(method, url, opts) {
          opts = opts || {};
          let bodyText = opts.body == null ? "" : typeof opts.body === "string" ? opts.body : JSON.stringify(opts.body);
          const headers = {};
          for (const [k, v] of Object.entries(opts.headers || {})) headers[k.toLowerCase()] = String(v);
          if (opts.body != null && typeof opts.body !== "string" && !headers["content-type"]) headers["content-type"] = "application/json";
          const req = {
            method: String(method || "GET").toUpperCase(), url: url || "/", headers,
            text: async () => bodyText,
            json: async () => JSON.parse(bodyText),
            async *[Symbol.asyncIterator]() { if (bodyText) yield bodyText; },
          };
          scope.__jspaBusy = (scope.__jspaBusy || 0) + 1;
          return new Promise((resolve) => {
            let done = false, chunks = "";
            let guard = null;
            const finish = (r) => { if (done) return; done = true; clearTimeout(guard); scope.__jspaBusy--; resolve(r); };
            const out = () => ({ status: res.statusCode, headers: Object.assign({}, res._headers), body: chunks, json() { return JSON.parse(chunks); }, text() { return chunks; } });
            const res = {
              statusCode: 200, headersSent: false, _headers: {},
              setHeader(n, v) { this._headers[String(n).toLowerCase()] = String(v); return this; },
              getHeader(n) { return this._headers[String(n).toLowerCase()]; },
              writeHead(status, h) { this.statusCode = status; for (const [k, v] of Object.entries(h || {})) this.setHeader(k, v); this.headersSent = true; return this; },
              write(chunk) { this.headersSent = true; chunks += String(chunk); return true; },
              end(chunk) { if (chunk != null) chunks += String(chunk); this.headersSent = true; finish(out()); return this; },
            };
            guard = setTimeout(() => finish({ status: 0, headers: {}, body: "(no response: res.end() was never called)", json() { throw new SyntaxError("No response body"); }, text() { return this.body; } }), 1000);
            Promise.resolve().then(() => handler(req, res)).catch((e) => {
              err("Error in request handler: " + (e && e.message));
              if (!done) { res.statusCode = 500; chunks = "Internal Server Error"; finish(out()); }
            });
          });
        },
      };
    }
    // tiny SQL database
    function db() {
      const tables = new Map();
      const sqlError = (m) => { const e = new Error(m); e.name = "SqliteError"; return e; };
      function tokenize(sql) {
        const re = /\s*(\?|'(?:[^']|'')*'|-?\d+(?:\.\d+)?|<=|>=|<>|!=|=|<|>|\(|\)|,|\*|;|[A-Za-z_][\w.]*)/y;
        const toks = []; let m; re.lastIndex = 0;
        const s = String(sql).trim();
        while (re.lastIndex < s.length) {
          const at = re.lastIndex;
          m = re.exec(s);
          if (!m) throw sqlError("near \"" + s.slice(at).trim().split(/\s/)[0] + "\": syntax error");
          toks.push(m[1]);
        }
        return toks.filter((t) => t !== ";");
      }
      function exec(sql, params) {
        const t = tokenize(sql); let i = 0, pi = 0;
        params = params || [];
        const peek = () => t[i], up = () => String(t[i] || "").toUpperCase();
        const next = () => t[i++];
        const expect = (w) => { if (up() !== w) throw sqlError("near \"" + (t[i] || "end") + "\": syntax error"); i++; };
        const table = (name) => { const tb = tables.get(String(name).toLowerCase()); if (!tb) throw sqlError("no such table: " + name); return tb; };
        const value = () => {
          const x = next();
          if (x === "?") { if (pi >= params.length) throw sqlError("Too few parameter values were provided"); return { lit: params[pi++] }; }
          if (x === undefined) throw sqlError("incomplete input");
          if (/^'/.test(x)) return { lit: x.slice(1, -1).replace(/''/g, "'") };
          if (/^-?\d/.test(x)) return { lit: Number(x) };
          if (x.toUpperCase() === "NULL") return { lit: null };
          if (x.toUpperCase() === "TRUE") return { lit: 1 };
          if (x.toUpperCase() === "FALSE") return { lit: 0 };
          return { col: x.includes(".") ? x.split(".").pop() : x };
        };
        const get = (row, o) => "lit" in o ? o.lit : (o.col in row ? row[o.col] : (() => { throw sqlError("no such column: " + o.col); })());
        const cmp = () => {
          if (up() === "(") { next(); const e = orExpr(); expect(")"); return e; }
          const left = value();
          if (up() === "IS") { next(); const not = up() === "NOT" ? (next(), true) : false; expect("NULL"); return (row) => (get(row, left) == null) !== not; }
          const op = next().toUpperCase();
          const right = value();
          return (row) => {
            const a = get(row, left), b = get(row, right);
            switch (op) {
              case "=": return a == b; case "!=": case "<>": return a != b;
              case "<": return a < b; case ">": return a > b; case "<=": return a <= b; case ">=": return a >= b;
              case "LIKE": { const re = new RegExp("^" + String(b).replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/%/g, ".*").replace(/_/g, ".") + "$", "i"); return re.test(String(a)); }
              default: throw sqlError("near \"" + op + "\": syntax error");
            }
          };
        };
        const andExpr = () => { const parts = [cmp()]; while (up() === "AND") { next(); parts.push(cmp()); } return (r) => parts.every((f) => f(r)); };
        function orExpr() { const parts = [andExpr()]; while (up() === "OR") { next(); parts.push(andExpr()); } return (r) => parts.some((f) => f(r)); }
        const where = () => { if (up() !== "WHERE") return () => true; next(); return orExpr(); };
        const kw = next(); const K = String(kw || "").toUpperCase();
        if (K === "CREATE") {
          expect("TABLE");
          let ifNot = false;
          if (up() === "IF") { next(); expect("NOT"); expect("EXISTS"); ifNot = true; }
          const name = next(); expect("(");
          const cols = [];
          while (peek() !== ")" && peek() !== undefined) {
            const col = { name: next(), type: "", pk: false, notNull: false, unique: false };
            while (peek() !== "," && peek() !== ")") { const w = up(); next(); if (w === "PRIMARY") { expect("KEY"); col.pk = true; } else if (w === "NOT") { expect("NULL"); col.notNull = true; } else if (w === "UNIQUE") col.unique = true; else if (w === "DEFAULT") col.def = value().lit; else col.type += w + " "; }
            col.type = col.type.trim();
            cols.push(col); if (peek() === ",") next();
          }
          expect(")");
          if (tables.has(name.toLowerCase())) { if (ifNot) return { changes: 0 }; throw sqlError("table " + name + " already exists"); }
          tables.set(name.toLowerCase(), { name, cols, rows: [], seq: 0 });
          return { changes: 0 };
        }
        if (K === "INSERT") {
          expect("INTO"); const tb = table(next());
          let cols = tb.cols.map((c) => c.name);
          if (peek() === "(") { next(); cols = []; while (peek() !== ")") { cols.push(next()); if (peek() === ",") next(); } next(); }
          expect("VALUES"); expect("(");
          const vals = []; while (peek() !== ")" && peek() !== undefined) { vals.push(value()); if (peek() === ",") next(); }
          expect(")");
          if (vals.length !== cols.length) throw sqlError(tb.name + " has " + cols.length + " columns but " + vals.length + " values were supplied");
          const row = {};
          for (const c of tb.cols) row[c.name] = c.def === undefined ? null : c.def;
          cols.forEach((c, k) => { if (!(c in row)) throw sqlError("table " + tb.name + " has no column named " + c); row[c] = vals[k].lit; });
          const pk = tb.cols.find((c) => c.pk);
          if (pk && row[pk.name] == null) row[pk.name] = tb.seq + 1;
          for (const c of tb.cols) {
            if (c.notNull && row[c.name] == null) throw sqlError("NOT NULL constraint failed: " + tb.name + "." + c.name);
            if ((c.unique || c.pk) && tb.rows.some((r) => r[c.name] === row[c.name])) throw sqlError("UNIQUE constraint failed: " + tb.name + "." + c.name);
          }
          if (pk) tb.seq = Math.max(tb.seq, Number(row[pk.name]) || 0);
          tb.rows.push(row);
          return { changes: 1, lastID: pk ? row[pk.name] : tb.rows.length };
        }
        if (K === "SELECT") {
          const cols = [];
          while (up() !== "FROM") {
            if (peek() === undefined) throw sqlError("incomplete input");
            if (up() === "COUNT") { next(); expect("("); expect("*"); expect(")"); cols.push({ count: true, as: "COUNT(*)" }); }
            else cols.push({ col: next() });
            if (up() === "AS") { next(); cols[cols.length - 1].as = next(); }
            if (peek() === ",") next();
          }
          next(); const tb = table(next());
          const w = where();
          let rows = tb.rows.filter(w);
          if (up() === "ORDER") { next(); expect("BY"); const c = next(); const desc = up() === "DESC" ? (next(), true) : (up() === "ASC" ? (next(), false) : false); rows = [...rows].sort((a, b) => (a[c] < b[c] ? -1 : a[c] > b[c] ? 1 : 0) * (desc ? -1 : 1)); }
          if (up() === "LIMIT") { next(); const n = Number(value().lit); let off = 0; if (up() === "OFFSET") { next(); off = Number(value().lit); } rows = rows.slice(off, off + n); }
          if (i < t.length) throw sqlError("near \"" + t[i] + "\": syntax error");
          if (cols.some((c) => c.count)) return [{ [cols[0].as]: rows.length }];
          return rows.map((r) => {
            if (cols.length === 1 && cols[0].col === "*") return Object.assign({}, r);
            const o = {};
            for (const c of cols) { if (!(c.col in r)) throw sqlError("no such column: " + c.col); o[c.as || c.col] = r[c.col]; }
            return o;
          });
        }
        if (K === "UPDATE") {
          const tb = table(next()); expect("SET");
          const sets = [];
          do { if (peek() === ",") next(); const c = next(); expect("="); sets.push([c, value()]); } while (peek() === ",");
          const w = where(); let changes = 0;
          for (const r of tb.rows) if (w(r)) { for (const [c, v] of sets) { if (!(c in r)) throw sqlError("no such column: " + c); r[c] = get(r, v); } changes++; }
          return { changes };
        }
        if (K === "DELETE") {
          expect("FROM"); const tb = table(next()); const w = where();
          const before = tb.rows.length; tb.rows = tb.rows.filter((r) => !w(r));
          return { changes: before - tb.rows.length };
        }
        throw sqlError("near \"" + (kw || "") + "\": syntax error");
      }
      const later = (fn) => new Promise((resolve, reject) => { try { resolve(fn()); } catch (e) { reject(e); } });
      return {
        exec: (sql) => later(() => { for (const s of String(sql).split(";").map((x) => x.trim()).filter(Boolean)) exec(s); }),
        run: (sql, params) => later(() => { const r = exec(sql, params); if (Array.isArray(r)) throw sqlError("run() is for statements that change data; use all() or get() for SELECT"); return r; }),
        all: (sql, params) => later(() => { const r = exec(sql, params); return Array.isArray(r) ? r : []; }),
        get: (sql, params) => later(() => { const r = exec(sql, params); return Array.isArray(r) ? r[0] : undefined; }),
        tables: () => [...tables.values()].map((x) => x.name),
      };
    }
    // assertions, a tiny test runner and mock functions
    class AssertionError extends Error { constructor(m) { super(m); this.name = "AssertionError"; } }
    const show = (v) => typeof format === "function" ? format(v) : String(v);
    const matches = (e, expected) => {
      if (!expected) return true;
      if (typeof expected === "function") return expected.prototype !== undefined && e instanceof expected;
      if (expected instanceof RegExp) return expected.test(e && e.message);
      return Object.entries(expected).every(([k, v]) => v instanceof RegExp ? v.test(e[k]) : e[k] === v);
    };
    const assert = {
      AssertionError,
      ok(v, m) { if (!v) throw new AssertionError(m || "Expected a truthy value but got " + show(v)); },
      equal(a, b, m) { if (!Object.is(a, b)) throw new AssertionError(m || "Expected " + show(a) + " to equal " + show(b)); },
      notEqual(a, b, m) { if (Object.is(a, b)) throw new AssertionError(m || "Expected " + show(a) + " not to equal " + show(b)); },
      deepEqual(a, b, m) { if (!deepEqual(a, b)) throw new AssertionError(m || "Expected " + show(a) + " to deeply equal " + show(b)); },
      match(s, re, m) { if (!re.test(String(s))) throw new AssertionError(m || "Expected " + show(s) + " to match " + re); },
      throws(fn, expected, m) {
        try { fn(); } catch (e) { if (!matches(e, expected)) throw new AssertionError(m || "The function threw the wrong error: " + (e && e.name) + ": " + (e && e.message)); return; }
        throw new AssertionError(m || "Expected the function to throw");
      },
      async rejects(p, expected, m) {
        try { await (typeof p === "function" ? p() : p); } catch (e) { if (!matches(e, expected)) throw new AssertionError(m || "The promise rejected with the wrong error: " + (e && e.name) + ": " + (e && e.message)); return; }
        throw new AssertionError(m || "Expected the promise to reject");
      },
    };
    function tests(opts) {
      const list = [], before = [], after = []; let prefix = [];
      const quiet = opts && opts.quiet;
      return {
        describe(name, fn) { prefix.push(name); try { fn(); } finally { prefix.pop(); } },
        test(name, fn) { list.push({ name: [...prefix, name].join(" > "), fn }); },
        beforeEach(fn) { before.push(fn); },
        afterEach(fn) { after.push(fn); },
        async run() {
          const results = [];
          for (const t of list) {
            let error = null;
            try { for (const b of before) await b(); await t.fn(); } catch (e) { error = e; }
            try { for (const a of after) await a(); } catch (e) { error = error || e; }
            results.push({ name: t.name, pass: !error, error: error ? (error.message || String(error)) : null });
            if (!quiet) log((error ? "✗ " : "✓ ") + t.name + (error ? " -> " + (error.message || error) : ""));
          }
          const passed = results.filter((r) => r.pass).length, failed = results.length - passed;
          if (!quiet) log(passed + " passed, " + failed + " failed");
          return { passed, failed, results };
        },
      };
    }
    function fn(impl) {
      let current = impl || (() => undefined);
      const f = function (...args) { f.calls.push(args); return current.apply(this, args); };
      f.calls = [];
      Object.defineProperty(f, "callCount", { get: () => f.calls.length });
      f.mockImplementation = (g) => { current = g; return f; };
      f.mockReturnValue = (v) => { current = () => v; return f; };
      f.mockResolvedValue = (v) => { current = () => Promise.resolve(v); return f; };
      f.mockRejectedValue = (e) => { current = () => Promise.reject(e); return f; };
      f.reset = () => { f.calls.length = 0; return f; };
      return f;
    }
    return { fs, path, process: proc, createServer, db, assert, tests, fn };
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
    try { scope.academy = makeAcademy(); } catch (e) { /* read-only global */ }
    // Web Crypto work (hashing, signing) keeps a run open until its promise settles, like a timer.
    try {
      const subtle = scope.crypto && scope.crypto.subtle;
      if (subtle && !subtle.__jspaTracked) {
        for (const name of ["digest", "importKey", "exportKey", "deriveBits", "deriveKey", "sign", "verify", "encrypt", "decrypt", "generateKey"]) {
          const real = subtle[name];
          if (typeof real !== "function") continue;
          const wrapped = function (...args) {
            scope.__jspaBusy = (scope.__jspaBusy || 0) + 1;
            let p;
            try { p = real.apply(subtle, args); } catch (e) { scope.__jspaBusy--; throw e; }
            return Promise.resolve(p).finally(() => { scope.__jspaBusy--; });
          };
          try { Object.defineProperty(subtle, name, { value: wrapped, configurable: true, writable: true }); } catch (e) { /* not writable */ }
        }
        try { Object.defineProperty(subtle, "__jspaTracked", { value: true }); } catch (e) { /* ignore */ }
      }
    } catch (e) { /* no Web Crypto */ }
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
      // Let promise chains that need no timers (such as the academy stand-ins) finish before checking for pending work.
      await new Promise((r) => realSetTimeout(r, 0));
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
