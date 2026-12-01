// Runs browser (DOM) examples, exercises and investigations in headless Chromium with the same
// instrumentation and execution core as the site's sandboxed preview, so validation covers DOM content too.
// Needs the Playwright dev dependency; if it is missing, DOM items are reported as skipped.
const path = require("path");
const WEB = path.join(__dirname, "../../web");
const SCRIPTS = ["assets/vendor/acorn.min.js", "assets/js/execution/instrument.js", "assets/js/execution/core.js", "sandbox/idb-shim.js", "sandbox/form-guard.js", "sandbox/focus-shim.js"].map((s) => path.join(WEB, s));
let browser = null, ctx = null, available = null;

async function start() {
  if (available !== null) return available;
  try { const { chromium } = require("playwright"); browser = await chromium.launch(); ctx = await browser.newContext(); available = true; }
  catch (e) { available = false; }
  return available;
}

async function run(code, { tests = [], html = "", css = "", settleMs = 300 } = {}) {
  if (!(await start())) return null;
  const page = await ctx.newPage();
  const uncaught = [];
  page.on("pageerror", (e) => uncaught.push("Uncaught " + (e.name || "Error") + ": " + e.message));
  try {
    await page.setContent("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><style>" + (css || "") + "</style></head><body>" + (html || "") + "</body></html>");
    for (const s of SCRIPTS) await page.addScriptTag({ path: s });
    return await page.evaluate(async ({ code, tests, settleMs }) => {
      // Same memory-only storage the site's sandboxed preview installs (an opaque-origin page has none).
      const mk = () => { const d = new Map(); return { get length() { return d.size; }, key: (i) => [...d.keys()][i] ?? null, getItem: (k) => (d.has(String(k)) ? d.get(String(k)) : null), setItem: (k, v) => { d.set(String(k), String(v)); }, removeItem: (k) => { d.delete(String(k)); }, clear: () => { d.clear(); } }; };
      for (const n of ["localStorage", "sessionStorage"]) { try { Object.defineProperty(window, n, { value: mk(), configurable: true }); } catch (e) {} }
      const core = JSPA_CORE_FACTORY(window);
      const prep = JSPAInstrument.prepare(code, { trace: false });
      if (!prep.ok) return { ok: false, output: [], tests: tests.map((t) => ({ name: t.name, pass: false, actual: "syntax error" })), error: prep.error };
      const r = await core.execute({ code: prep.code, source: code, tests, settleMs }, {});
      return JSON.parse(JSON.stringify(r));
    }, { code, tests, settleMs }).then((r) => { uncaught.forEach((text) => r.output.push({ level: "error", text })); return r; });
  } catch (e) {
    // e.g. a form submitted without preventDefault navigated the page away
    return { ok: false, output: [], tests: tests.map((t) => ({ name: t.name, pass: false, actual: "The page navigated or crashed: " + e.message.split("\n")[0] })), error: { name: "PageError", message: e.message.split("\n")[0] } };
  } finally { await page.close(); }
}
async function stop() { if (browser) await browser.close(); browser = null; ctx = null; available = null; }
module.exports = { run, stop, start };
