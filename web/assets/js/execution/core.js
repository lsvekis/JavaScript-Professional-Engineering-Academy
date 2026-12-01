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
      while ((pendingTimers > 0 || (scope.__jspaBusy || 0) > 0) && now() < deadline) await new Promise((r) => realSetTimeout(r, 10));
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
