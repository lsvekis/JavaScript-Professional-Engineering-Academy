/* Runs inside a per-run sandboxed iframe (srcdoc, sandbox="allow-scripts", opaque origin).
   The learner's HTML and CSS are already in this document; the JavaScript arrives by postMessage. */
(function () {
  "use strict";
  const core = JSPA_CORE_FACTORY(window);
  const reply = (msg) => parent.postMessage(msg, "*");
  let nonce = null, apiRef = null;
  const inspectFn = () => (apiRef && typeof apiRef.inspect === "function" ? apiRef.inspect() : undefined);
  // Memory-only storage shim: an opaque-origin page has no localStorage. The parent can pass a snapshot in and
  // receives every change, which lets lessons simulate "reload the page and the data is still there".
  function makeStorage(initial, name) {
    const data = new Map(Object.entries(initial || {}));
    const notify = () => reply({ type: "storage", nonce, name, data: Object.fromEntries(data) });
    return {
      get length() { return data.size; },
      key: (i) => [...data.keys()][i] ?? null,
      getItem: (k) => (data.has(String(k)) ? data.get(String(k)) : null),
      setItem: (k, v) => { data.set(String(k), String(v)); notify(); },
      removeItem: (k) => { data.delete(String(k)); notify(); },
      clear: () => { data.clear(); notify(); },
    };
  }
  function postInspect() {
    if (!apiRef || typeof apiRef.inspect !== "function") return;
    try { reply({ type: "inspect", nonce, value: core.format(JSON.parse(JSON.stringify(inspectFn()))), json: JSON.stringify(inspectFn(), null, 2) }); }
    catch (e) { reply({ type: "inspect", nonce, value: "Could not read state: " + e.message }); }
  }
  ["click", "input", "change", "submit", "keydown"].forEach((t) => document.addEventListener(t, () => setTimeout(postInspect, 0), true));
  window.addEventListener("error", (e) => { reply({ type: "line", nonce, line: { level: "error", text: "Uncaught " + (e.error && e.error.name ? e.error.name + ": " + e.error.message : e.message) } }); });
  window.addEventListener("unhandledrejection", (e) => { reply({ type: "line", nonce, line: { level: "error", text: "Uncaught (in promise) " + core.format(e.reason) } }); });
  window.addEventListener("message", async (ev) => {
    if (ev.source !== parent) return;
    const m = ev.data || {};
    if (m.type !== "run") return;
    nonce = m.nonce;
    try { Object.defineProperty(window, "localStorage", { value: makeStorage(m.storage && m.storage.local, "local"), configurable: true }); } catch (e) {}
    try { Object.defineProperty(window, "sessionStorage", { value: makeStorage(m.storage && m.storage.session, "session"), configurable: true }); } catch (e) {}
    const prep = JSPAInstrument.prepare(m.code, { trace: false });
    if (!prep.ok) { reply({ type: "result", nonce, result: { ok: false, output: [], tests: (m.tests || []).map((t) => ({ name: t.name, pass: false, hidden: !!t.hidden, expected: "", actual: "Not run: the code has a syntax error.", explain: t.explain || "" })), error: prep.error, ms: 0, runtime: "dom-sandbox" } }); return; }
    let code = prep.code;
    if (m.inspect) code += "\n;try{__jspa.inspect=()=>(" + m.inspect + ")}catch(e){}";
    const req = { code, source: m.code, tests: m.tests || [], settleMs: m.settleMs == null ? 300 : m.settleMs, maxLoops: m.maxLoops };
    let streamed = false;
    const res = await core.execute(req, { onApi: (a) => { apiRef = a; }, onLine: (line) => { if (streamed) reply({ type: "line", nonce, line }); } });
    streamed = true; // lines produced later (for example by click handlers) stream to the parent
    reply({ type: "result", nonce, result: JSON.parse(JSON.stringify(Object.assign(res, { runtime: "dom-sandbox" }))) });
    postInspect();
  });
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", () => reply({ type: "dom-ready" }));
  else reply({ type: "dom-ready" });
})();
