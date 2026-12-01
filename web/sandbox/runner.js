/* Sandbox host: receives run requests from the academy page, prepares code, runs it in a fresh Worker. */
(function () {
  "use strict";
  let workerUrl = null, workerOk = true;
  try {
    workerUrl = URL.createObjectURL(new Blob([JSPA_CORE_FACTORY.toString() + "\nJSPA_CORE_FACTORY(self).listen();"], { type: "text/javascript" }));
  } catch (e) { workerOk = false; }
  const fallbackCore = JSPA_CORE_FACTORY(window);
  const reply = (msg) => parent.postMessage(msg, "*"); // the parent checks event.source; results contain only the learner's own output

  function runInWorker(req, timeoutMs) {
    return new Promise((resolve) => {
      let w;
      try { w = new Worker(workerUrl); } catch (e) { workerOk = false; resolve(null); return; }
      const timer = setTimeout(() => {
        w.terminate();
        resolve({ ok: false, output: [], tests: [], ms: timeoutMs, error: { name: "TimeoutError", message: "The code was stopped after " + (timeoutMs / 1000) + " seconds. Look for a loop that never ends or a task that never finishes.", line: null, timeout: true }, runtime: "worker" });
      }, timeoutMs);
      w.onmessage = (ev) => {
        if (ev.data && ev.data.type === "result") { clearTimeout(timer); w.terminate(); const r = ev.data.result; r.runtime = "worker"; resolve(r); }
      };
      w.onerror = (ev) => { ev.preventDefault(); clearTimeout(timer); w.terminate(); resolve({ ok: false, output: [], tests: [], error: { name: "Error", message: ev.message || "The worker failed to start.", line: null }, runtime: "worker" }); };
      w.postMessage({ type: "run", id: 1, req });
    });
  }

  window.addEventListener("message", async (ev) => {
    if (ev.source !== parent) return;
    const m = ev.data || {};
    if (m.type !== "run") return;
    const prep = JSPAInstrument.prepare(m.code, { trace: !!m.trace });
    if (!prep.ok) { reply({ type: "result", nonce: m.nonce, result: { ok: false, output: [], tests: (m.tests || []).map((t) => ({ name: t.name, hidden: !!t.hidden, pass: false, expected: "", actual: "Not run: the code has a syntax error.", explain: t.explain || "" })), error: prep.error, ms: 0, runtime: "parser" } }); return; }
    const req = { code: prep.code, source: m.code, tests: m.tests || [], traceEnabled: !!m.trace, settleMs: m.settleMs, maxLoops: m.maxLoops };
    let result = workerOk ? await runInWorker(req, m.timeoutMs || 5000) : null;
    if (!result) { result = await fallbackCore.execute(req); result.runtime = "iframe-fallback"; }
    if (result.error && result.error.line && !result.error.loopLimit) result.error.col = null; // columns shift after instrumentation
    reply({ type: "result", nonce: m.nonce, result: JSON.parse(JSON.stringify(result)) });
  });
  reply({ type: "runner-ready" });
})();
