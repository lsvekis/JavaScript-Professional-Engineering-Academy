// Prediction activity: commit to an answer, then run the real code to compare.
import { h, inline } from "../core/dom.js";
import { highlight } from "./highlight.js";
import { runJS } from "../execution/client.js";
import { renderConsole } from "./runpanel.js";
import * as progress from "../core/progress.js";

export function mountPrediction(host, p, lessonId) {
  host.innerHTML = "";
  const pre = h("pre", { class: "static-code", tabindex: "0", "aria-label": "Code to predict" }); pre.innerHTML = highlight(p.code, "js");
  const fs = h("fieldset", { class: "choices" }); const lg = h("legend"); lg.innerHTML = inline(p.question); fs.append(lg);
  p.options.forEach((o, i) => { const l = h("label", { class: "choice" }, h("input", { type: "radio", name: lessonId + "-predict", value: String(i) })); const s = h("span", { class: "mono" }); s.innerHTML = inline(o); l.append(s); fs.append(l); });
  const fb = h("div", { "aria-live": "polite" }); const out = h("div", { class: "console", hidden: true });
  const btn = h("button", { type: "button", class: "primary" }, "Lock in my prediction and run");
  btn.addEventListener("click", async () => {
    const sel = fs.querySelector("input:checked"); if (!sel) { fb.className = "feedback no"; fb.textContent = "Choose your prediction first."; return; }
    btn.disabled = true;
    const r = await runJS(p.code); out.hidden = false; renderConsole(out, r.output, { title: "Actual output" });
    const ok = Number(sel.value) === p.answer;
    fb.className = "feedback " + (ok ? "ok" : "no"); fb.innerHTML = "<strong>" + (ok ? "Your prediction matched." : "Your prediction did not match.") + "</strong> " + inline(p.explanation);
    btn.disabled = false; btn.textContent = "Run again";
    progress.record("prediction:" + lessonId, (c) => ({ answered: true, correct: c.answered ? c.correct : ok }));
  });
  host.append(pre, fs, h("div", { class: "runbar" }, btn), out, fb);
}
