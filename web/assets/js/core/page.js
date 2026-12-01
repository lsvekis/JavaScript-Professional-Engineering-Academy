// Entry point for every academy page: shell behaviour plus hydration of interactive components.
import { initShell } from "./ui.js";
import { pageData, $$ } from "./dom.js";
import { BASE } from "../execution/client.js";
import * as progress from "./progress.js";

async function hydrate() {
  initShell();
  const data = pageData();
  if (data.lessonId) progress.record("lesson:" + data.lessonId, (c) => ({ visited: true, visits: (c.visits || 0) + 1 }));
  const jobs = [];
  if ($$("[data-example]").length) {
    const { createRunPanel } = await import("../components/runpanel.js");
    $$("[data-example]").forEach((host) => {
      const ex = data.examples[host.dataset.example]; if (!ex) return;
      const target = host.querySelector(".code-slot");
      createRunPanel(target, { env: ex.env, code: ex.code, html: ex.html, css: ex.css, filename: ex.filename, label: "Example code: " + ex.title, base: BASE, downloadName: ex.id + ".js",
        onResult: () => progress.record("example:" + ex.id, (c) => ({ runs: (c.runs || 0) + 1 })) });
    });
  }
  if ($$("[data-exercise]").length) {
    const { mountExercise } = await import("../components/exercise.js");
    for (const host of $$("[data-exercise]")) { const ex = data.exercises[host.dataset.exercise]; if (ex) jobs.push(mountExercise(host, ex, { base: BASE })); }
  }
  if ($$("[data-quiz]").length) {
    const { mountQuiz } = await import("../components/quiz.js");
    for (const host of $$("[data-quiz]")) jobs.push(mountQuiz(host, data.quiz[host.dataset.quiz] || []));
  }
  if ($$("[data-prediction]").length) {
    const { mountPrediction } = await import("../components/prediction.js");
    $$("[data-prediction]").forEach((host) => mountPrediction(host, data.prediction, data.lessonId));
  }
  if ($$("[data-debug]").length) {
    const { mountDebug } = await import("../components/debug.js");
    for (const host of $$("[data-debug]")) { const d = data.debugging[host.dataset.debug]; if (d) jobs.push(mountDebug(host, d, { base: BASE })); }
  }
  for (const host of $$("[data-object]")) {
    const mod = await import("../objects/" + host.dataset.object + ".js");
    jobs.push(Promise.resolve(mod.mount(host, (data.objects || {})[host.dataset.object] || {}, { base: BASE })));
  }
  for (const host of $$("[data-workspace]")) {
    const mod = await import("../workspaces/" + host.dataset.workspace + ".js");
    jobs.push(Promise.resolve(mod.mount(host, data, { base: BASE })));
  }
  // beginner / professional explanation switch
  $$("[data-explain]").forEach((wrap) => {
    const btns = $$("[data-explain-set]", wrap), panes = $$("[data-explain-pane]", wrap);
    const set = (v) => { btns.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.explainSet === v))); panes.forEach((p) => (p.hidden = p.dataset.explainPane !== v)); try { localStorage.setItem("jspa-explain", v); } catch (e) {} };
    btns.forEach((b) => b.addEventListener("click", () => set(b.dataset.explainSet)));
    let v = "beginner"; try { v = localStorage.getItem("jspa-explain") || (document.body.dataset.mode === "professional" ? "professional" : "beginner"); } catch (e) {}
    set(v);
  });
  // copy buttons for AI prompts: copy the <pre> in the same prompt block
  $$("[data-copy-prompt]").forEach((b) => b.addEventListener("click", async () => {
    const { copyText } = await import("./dom.js");
    const pre = b.closest(".prompt")?.querySelector("pre"); if (pre) copyText(pre.textContent);
  }));
  // search boxes that filter a list on the page
  $$("[data-filter-target]").forEach((inp) => {
    const items = $$(inp.dataset.filterTarget);
    const out = document.createElement("p"); out.className = "small muted"; out.setAttribute("aria-live", "polite"); inp.after(out);
    const run = () => { const q = inp.value.trim().toLowerCase(); let n = 0; items.forEach((el) => { const show = !q || el.textContent.toLowerCase().includes(q); el.hidden = !show; if (show) n++; }); out.textContent = q ? n + " of " + items.length + " shown" : ""; };
    inp.addEventListener("input", run);
  });
  // lesson / exercise state badges
  if ($$("[data-lesson-state],[data-exercise-state]").length) {
    jobs.push((async () => {
      const { loadCurriculum } = await import("./ui.js");
      const c = await loadCurriculum(); const d = await progress.store.all();
      $$("[data-lesson-state]").forEach((el) => { const L = c.lessons.find((l) => l.id === el.dataset.lessonState); if (!L) return; const s = progress.computeLessonState(L, d).state; el.innerHTML = ""; const dot = document.createElement("i"); dot.className = "state-dot"; dot.dataset.s = s; el.append(dot, progress.STATE_LABEL[s]); });
      $$("[data-exercise-state]").forEach((el) => { const p = (d["exercise:" + el.dataset.exerciseState] || {}).passed; el.textContent = p ? "✓ Passed" : "Not passed yet"; el.className = "small " + (p ? "ok-text" : "muted"); });
    })());
  }
  // prediction on learning object pages
  for (const host of $$("[data-object-predict]")) {
    if (!data.objectPrediction) continue;
    const p = data.objectPrediction; host.nextElementSibling?.remove();
    const { mountPrediction } = await import("../components/prediction.js");
    const code = p.code || ""; // object predictions are answered against the object above, not by running code
    if (code) mountPrediction(host, p, "object"); else jobs.push(import("../components/quiz.js").then(({ mountQuiz }) => mountQuiz(host, [{ id: "objpred-" + location.pathname.split("/").filter(Boolean).pop(), typeLabel: "Predict, then test it above", question: p.question, options: p.options, answer: p.answer, explanations: p.options.map((_, i) => (i === p.answer ? p.explanation : "Try it in the tool above to see the real result.")) }], { record: false })));
  }
  await Promise.all(jobs);
  document.documentElement.dataset.hydrated = "true";
  document.dispatchEvent(new CustomEvent("jspa-ready"));
}
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", hydrate); else hydrate();
