// Assessments: the diagnostic placement check and module mastery assessments (questions + a practical task).
import { h, inline, announce } from "../core/dom.js";
import { highlight } from "../components/highlight.js";
import { createRunPanel } from "../components/runpanel.js";
import * as progress from "../core/progress.js";

function questionBlock(q, i) {
  const fs = h("fieldset", { class: "choices panel", "data-qid": q.id });
  const lg = h("legend"); lg.innerHTML = (q.skill ? '<span class="badge">' + inline(q.skill) + "</span> " : "") + (i + 1) + ". " + inline(q.question); fs.append(lg);
  if (q.code) { const pre = h("pre", { class: "static-code", tabindex: "0" }); pre.innerHTML = highlight(q.code, "js"); fs.append(pre); }
  q.options.forEach((o, n) => { const l = h("label", { class: "choice" }, h("input", { type: "radio", name: q.id, value: String(n) })); const s = h("span"); s.innerHTML = inline(o); l.append(s); fs.append(l); });
  fs.append(h("div", { class: "qfb", "aria-live": "polite" }));
  return fs;
}
function score(host, qs) {
  return qs.map((q) => { const fs = host.querySelector('[data-qid="' + q.id + '"]'); const sel = fs.querySelector("input:checked"); const pick = sel ? Number(sel.value) : -1; const ok = pick === q.answer;
    const fb = fs.querySelector(".qfb"); fb.className = "qfb feedback " + (ok ? "ok" : "no"); fb.innerHTML = (pick < 0 ? "<strong>Not answered.</strong> " : ok ? "<strong>Correct.</strong> " : "<strong>Not correct.</strong> ") + inline((q.explanations || [])[q.answer] || "");
    return { q, ok, answered: pick >= 0 }; });
}

export async function mount(host, data, { base }) {
  const a = data.assessment; host.innerHTML = "";
  const qHost = h("div"); a.questions.forEach((q, i) => qHost.append(questionBlock(q, i)));
  const result = h("div", { "aria-live": "polite" });
  const submit = h("button", { type: "button", class: "primary" }, a.kind === "diagnostic" ? "See my result" : "Check my answers");
  host.append(h("p", { class: "small muted" }, a.questions.length + " questions" + (a.practical ? " and a practical task" : "") + ". Answers are checked in your browser; nothing is sent anywhere."), qHost);
  let practicalPassed = false, practicalPanel = null;
  if (a.practical) {
    const p = a.practical; const ph = h("div");
    const ins = h("ol", { class: "small" }); p.instructions.forEach((s) => { const li = h("li"); li.innerHTML = inline(s); ins.append(li); });
    host.append(h("section", { class: "panel" }, h("h2", {}, "Practical task: " + p.title), ins, ph));
    practicalPanel = createRunPanel(ph, { env: p.env || "worker", html: p.html || "", css: p.css || "", code: p.starter, tests: p.tests, label: "Practical task code", filename: "task.js", base, runLabel: "Run Code and Tests", showVisualize: false,
      onResult: (r, sum) => { practicalPassed = !!(sum && sum.all); } });
  }
  host.append(h("div", { class: "runbar" }, submit), result);
  submit.addEventListener("click", async () => {
    const res = score(host, a.questions);
    const right = res.filter((x) => x.ok).length, total = res.length, pct = Math.round((right / total) * 100);
    result.innerHTML = "";
    if (a.kind === "diagnostic") {
      const by = {}; res.forEach((x) => { const k = x.q.band || "foundations"; by[k] = by[k] || { right: 0, total: 0 }; by[k].total++; if (x.ok) by[k].right++; });
      const rec = (a.bands || []).find((b) => { const s = by[b.id] || { right: 0, total: 1 }; return s.right / s.total < (b.threshold || 0.75); }) || a.bands.at(-1);
      result.className = "panel";
      result.append(h("h2", {}, "Your result: " + right + " of " + total + " (" + pct + "%)"),
        h("ul", {}, (a.bands || []).map((b) => { const s = by[b.id] || { right: 0, total: 0 }; return h("li", {}, b.title + ": " + s.right + " of " + s.total); })),
        h("p", {}, h("strong", {}, "Recommended start: "), rec.recommend), h("p", {}, h("a", { class: "btn btn-primary", href: base + rec.url }, rec.cta || "Go there →")),
        h("p", { class: "small muted" }, "This check places you; it is not a grade. You can retake it any time, and every lesson stays open whatever your result."));
      progress.record("assessment:" + a.id, { taken: true, score: pct, recommended: rec.id });
    } else {
      const quizOk = pct >= (a.passMark || 80);
      const passed = quizOk && (!a.practical || practicalPassed);
      result.className = "feedback " + (passed ? "ok" : "no");
      result.append(h("strong", {}, passed ? "Module mastery demonstrated. " : "Not yet. "), "Questions: " + right + " of " + total + " (" + pct + "%, pass mark " + (a.passMark || 80) + "%). ",
        a.practical ? "Practical task: " + (practicalPassed ? "all tests pass." : "run the practical task until all tests pass.") : "");
      const prev = (await progress.read("assessment:" + a.id)) || {};
      progress.record("assessment:" + a.id, { taken: true, score: Math.max(pct, prev.score || 0), passed: passed || !!prev.passed });
    }
    announce(result.textContent.slice(0, 200));
  });
  host.jspaAssessment = { practicalPanel };
}
