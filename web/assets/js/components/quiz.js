// Knowledge checks: one question at a time is not forced; every option has its own explanation.
import { h, inline } from "../core/dom.js";
import { highlight } from "./highlight.js";
import * as progress from "../core/progress.js";

export async function mountQuiz(host, questions, { onScore, record = true, title = "" } = {}) {
  host.innerHTML = "";
  const score = { correct: 0, answered: 0, total: questions.length };
  const summary = h("p", { class: "small muted", "aria-live": "polite" });
  if (title) host.append(h("h3", {}, title));
  for (const [qi, q] of questions.entries()) {
    const prev = record ? await progress.read("quiz:" + q.id) : null;
    const fs = h("fieldset", { class: "choices panel" });
    const lg = h("legend"); lg.innerHTML = '<span class="badge">' + (q.typeLabel || "Question") + "</span> " + (qi + 1) + ". " + inline(q.question);
    fs.append(lg);
    if (q.code) { const pre = h("pre", { class: "static-code", tabindex: "0" }); pre.innerHTML = highlight(q.code, "js"); fs.append(pre); }
    q.options.forEach((opt, i) => { const l = h("label", { class: "choice" }, h("input", { type: "radio", name: q.id, value: String(i) })); const s = h("span"); s.innerHTML = inline(opt); l.append(s); fs.append(l); });
    const fb = h("div", { "aria-live": "polite" });
    const btn = h("button", { type: "button", class: "btn-sm" }, "Check answer");
    btn.addEventListener("click", () => {
      const sel = fs.querySelector("input:checked");
      if (!sel) { fb.className = "feedback no"; fb.textContent = "Choose an answer first."; return; }
      const i = Number(sel.value), ok = i === q.answer;
      fs.querySelectorAll(".choice").forEach((c, ci) => { c.classList.toggle("correct", ok && ci === i); c.classList.toggle("wrong", !ok && ci === i); });
      fb.className = "feedback " + (ok ? "ok" : "no");
      fb.innerHTML = "<strong>" + (ok ? "Correct." : "Not quite.") + "</strong> " + inline((q.explanations && q.explanations[i]) || "") + (ok ? "" : " <em>Try another answer.</em>");
      if (!fs.dataset.answered) { fs.dataset.answered = "1"; score.answered++; if (ok) score.correct++; }
      else if (ok && !fs.dataset.correct) score.correct += 0; // first answer counts for scoring
      if (ok) fs.dataset.correct = "1";
      if (record) progress.record("quiz:" + q.id, (c) => ({ answered: true, correct: c.answered ? !!c.correct : ok, attempts: (c.attempts || 0) + 1 }));
      summary.textContent = "First-try score: " + score.correct + " of " + score.answered + " answered (" + score.total + " questions).";
      onScore && onScore(score);
    });
    if (prev && prev.answered) fs.append(h("p", { class: "tiny muted" }, prev.correct ? "You answered this correctly before." : "You answered this before; your first answer was not correct."));
    fs.append(btn, fb); host.append(fs);
  }
  host.append(summary);
  return score;
}
