// Parent-side client for the sandboxed execution environment.
// JavaScript-only code runs in a Worker inside a hidden sandboxed iframe (sandbox/runner.html).
// DOM code runs in a fresh sandboxed iframe per run (srcdoc + sandbox/dom-runner.js).
// Neither iframe has allow-same-origin, so learner code cannot reach this page, its storage or cookies.
export const BASE = new URL("../../../", import.meta.url).href;
let runnerFrame = null, runnerReady = null, seq = 0;
const pending = new Map();

function nonce() { return "r" + (++seq) + "-" + Math.random().toString(36).slice(2); }

window.addEventListener("message", (ev) => {
  const m = ev.data || {};
  if (runnerFrame && ev.source === runnerFrame.contentWindow) {
    if (m.type === "runner-ready" && runnerReady) runnerReady.resolve();
    if (m.type === "result" && pending.has(m.nonce)) { pending.get(m.nonce)(m.result); pending.delete(m.nonce); }
  }
});

function ensureRunner() {
  if (runnerReady) return runnerReady.promise;
  let resolve; const promise = new Promise((r) => (resolve = r));
  runnerReady = { promise, resolve };
  runnerFrame = document.createElement("iframe");
  runnerFrame.setAttribute("sandbox", "allow-scripts");
  runnerFrame.setAttribute("title", "Code runner (hidden)");
  runnerFrame.setAttribute("aria-hidden", "true");
  runnerFrame.tabIndex = -1;
  runnerFrame.style.cssText = "position:absolute;width:1px;height:1px;border:0;left:-9999px;top:0";
  runnerFrame.src = BASE + "sandbox/runner.html";
  document.body.appendChild(runnerFrame);
  return promise;
}

/** Run plain JavaScript. opts: { tests, trace, timeoutMs, settleMs } → result object from core.js */
export async function runJS(code, opts = {}) {
  await ensureRunner();
  const n = nonce();
  const timeoutMs = opts.timeoutMs || 5000;
  return new Promise((resolve) => {
    const guard = setTimeout(() => {
      // The runner itself stopped answering: rebuild it so the next run starts clean.
      pending.delete(n); runnerFrame.remove(); runnerFrame = null; runnerReady = null;
      resolve({ ok: false, output: [], tests: [], error: { name: "TimeoutError", message: "The code runner stopped responding and was restarted.", line: null, timeout: true } });
    }, timeoutMs + (opts.settleMs || 1500) + 4000);
    pending.set(n, (r) => { clearTimeout(guard); resolve(r); });
    runnerFrame.contentWindow.postMessage({ type: "run", nonce: n, code, tests: opts.tests || [], trace: !!opts.trace, timeoutMs, settleMs: opts.settleMs, maxLoops: opts.maxLoops }, "*");
  });
}

const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

/**
 * Run a browser (DOM) example in the given iframe element.
 * files: { html, css, js }. opts: { tests, inspect, storage, onLine, onInspect, onStorage, timeoutMs }
 */
export function runDOM(frame, files, opts = {}) {
  const n = nonce();
  return new Promise((resolve) => {
    let done = false;
    const onMsg = (ev) => {
      if (ev.source !== frame.contentWindow) return;
      const m = ev.data || {};
      if (m.type === "dom-ready") { frame.contentWindow.postMessage({ type: "run", nonce: n, code: files.js || "", tests: opts.tests || [], inspect: opts.inspect || null, storage: opts.storage || null, settleMs: opts.settleMs }, "*"); return; }
      if (m.nonce !== n) return;
      if (m.type === "result" && !done) { done = true; clearTimeout(timer); resolve(m.result); }
      else if (m.type === "line" && opts.onLine) opts.onLine(m.line);
      else if (m.type === "inspect" && opts.onInspect) opts.onInspect(m);
      else if (m.type === "storage" && opts.onStorage) opts.onStorage(m.name, m.data);
    };
    if (frame._jspaListener) window.removeEventListener("message", frame._jspaListener);
    frame._jspaListener = onMsg;
    window.addEventListener("message", onMsg);
    const timer = setTimeout(() => { if (!done) { done = true; frame.srcdoc = "<p style='font:14px system-ui;padding:1em'>Stopped: the preview did not finish within the time limit.</p>"; resolve({ ok: false, output: [], tests: [], error: { name: "TimeoutError", message: "The preview did not finish in time and was stopped.", line: null, timeout: true } }); } }, opts.timeoutMs || 8000);
    frame.setAttribute("sandbox", "allow-scripts allow-forms");
    const scripts = ["assets/vendor/acorn.min.js", "assets/js/execution/instrument.js", "assets/js/execution/core.js", "sandbox/idb-shim.js", "sandbox/form-guard.js", "sandbox/focus-shim.js", "sandbox/dom-runner.js"]
      .map((s) => '<script src="' + esc(BASE + s) + '"></script>').join("");
    // Learner HTML is placed as-is inside the sandboxed document; it cannot reach this page.
    frame.srcdoc = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
      + "<style>body{font:16px/1.5 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:12px;color:#1b1f2a;background:#fff}</style>"
      + "<style>" + (files.css || "").replace(/<\/style/gi, "<\\/style") + "</style>" + scripts + "</head><body>" + (files.html || "") + "</body></html>";
  });
}
