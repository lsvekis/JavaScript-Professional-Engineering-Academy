// Debugging investigation: reproduce → observe → hypothesise → repair → verify → understand.
import { createRunPanel } from "./runpanel.js";
import { h, inline, toast } from "../core/dom.js";
import { highlight } from "./highlight.js";
import * as progress from "../core/progress.js";

export async function mountDebug(host, d, { base = "" } = {}) {
  const saved = (await progress.read("debug:" + d.id)) || {};
  host.innerHTML = "";
  const status = h("span", { class: "badge " + (saved.solved ? "ok" : "") }, saved.solved ? "Solved" : "Open case");
  host.append(h("div", { class: "row" }, h("span", { class: "badge info" }, d.category), status));
  host.append(h("h3", {}, d.title));
  const p = h("p"); p.innerHTML = inline(d.problem); host.append(p);
  const steps = h("ol", { class: "small" }); d.reproduce.forEach((s) => { const li = h("li"); li.innerHTML = inline(s); steps.append(li); });
  host.append(h("div", { class: "grid-2" },
    h("div", { class: "note ok" }, h("strong", {}, "Expected behaviour"), h("p", {}, d.expected)),
    h("div", { class: "note warn" }, h("strong", {}, "Actual behaviour"), h("p", {}, d.actual))));
  host.append(h("p", {}, h("strong", {}, "Reproduce it")), steps);
  host.append(h("p", { class: "small muted" }, "Investigation tools: Run Code shows the console and any error, Explain Error decodes it, Visualize steps through the code line by line, and Verify Fix runs the automated checks."));
  const ph = h("div"); host.append(ph);
  const panel = createRunPanel(ph, { env: d.env || "worker", html: d.html || "", css: d.css || "", code: saved.code || d.broken, resetCode: d.broken, filename: d.filename || "broken.js", label: "Code under investigation: " + d.title, base, downloadName: d.id + "-broken.js" });
  const verify = h("button", { type: "button", class: "primary" }, "✓ Verify Fix");
  const hintBtn = h("button", { type: "button" }, "Hint 1 of " + d.hints.length);
  const bar = ph.querySelector(".runbar"); bar.insertBefore(verify, bar.children[1]); bar.insertBefore(hintBtn, bar.children[2]);
  const hints = h("div", { "aria-live": "polite" }); const reveal = h("div");
  ph.after(hints, reveal);
  let shown = 0;
  hintBtn.addEventListener("click", () => {
    if (shown >= d.hints.length) return; const hd = h("div", { class: "hint" }, h("strong", {}, "Hint " + (shown + 1) + ": ")); const s = h("span"); s.innerHTML = inline(d.hints[shown]); hd.append(s); hints.append(hd); shown++;
    hintBtn.textContent = shown < d.hints.length ? "Hint " + (shown + 1) + " of " + d.hints.length : "All hints shown"; hintBtn.disabled = shown >= d.hints.length;
  });
  const explainBtn = h("button", { type: "button", class: "btn-sm" }, "Show root cause and corrected source");
  const showCause = () => {
    reveal.innerHTML = "";
    const pre = h("pre", { class: "static-code", tabindex: "0" }); pre.innerHTML = highlight(d.fixed, "js");
    const rc = h("p"); rc.innerHTML = inline(d.rootCause);
    const pv = h("ul"); d.prevention.forEach((x) => { const li = h("li"); li.innerHTML = inline(x); pv.append(li); });
    reveal.append(h("div", { class: "panel" }, h("h4", {}, "Root cause"), rc, h("h4", {}, "Corrected source"), pre, h("h4", {}, "How to prevent it"), pv));
    explainBtn.remove();
  };
  explainBtn.addEventListener("click", showCause);
  reveal.append(explainBtn);
  if (saved.solved) showCause();
  verify.addEventListener("click", async () => {
    const r = await panel.run({ tests: d.tests, testsTitle: "Verification" });
    const ok = r.tests && r.tests.length && r.tests.every((t) => t.pass);
    progress.record("debug:" + d.id, (c) => ({ attempts: (c.attempts || 0) + 1, code: panel.code, solved: c.solved || ok }));
    if (ok) { status.className = "badge ok"; status.textContent = "Solved"; toast("Case closed: the fix passes every check."); showCause(); }
  });
}
