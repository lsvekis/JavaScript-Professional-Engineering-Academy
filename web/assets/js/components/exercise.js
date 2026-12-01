// Guided exercise engine: predict → edit → run → test, with three-level hints, Explain Error,
// reset, download and a solution that is only offered after a genuine attempt.
import { createRunPanel } from "./runpanel.js";
import { h, inline, announce, toast, download } from "../core/dom.js";
import { highlight } from "./highlight.js";
import * as progress from "../core/progress.js";

const TYPE = { A: "Exercise A · Explore and modify", B: "Exercise B · Complete the implementation", C: "Exercise C · Build independently" };

export async function mountExercise(host, ex, { base = "" } = {}) {
  const saved = (await progress.read("exercise:" + ex.id)) || {};
  host.innerHTML = "";
  if (saved.passed) host.classList.add("passed");
  const status = h("span", { class: "badge " + (saved.passed ? "ok" : "") }, saved.passed ? "Passed" : "Not passed yet");
  host.append(h("div", { class: "row" }, h("span", { class: "xtype" }, TYPE[ex.type] || "Exercise"), status));
  host.append(h("h3", { id: ex.id }, ex.title));
  host.append(h("p", {}, h("strong", {}, "Objective: "), ex.objective));
  const ins = h("ol", { class: "small" }); ex.instructions.forEach((s) => { const li = h("li"); li.innerHTML = inline(s); ins.append(li); });
  host.append(h("div", {}, h("strong", {}, "Instructions"), ins));
  const io = h("dl", { class: "kv small" });
  if (ex.sampleInput) io.append(h("dt", {}, "Sample input"), h("dd", {}, ex.sampleInput));
  io.append(h("dt", {}, "Expected output"), h("dd", {}, h("div", { class: "expected" }, ex.expectedOutput)));
  host.append(io);

  // Exercise A: predict before running
  if (ex.prediction) {
    const fs = h("fieldset", { class: "choices" }, h("legend", {}, "Predict first: " + ex.prediction.question));
    const name = ex.id + "-pred";
    ex.prediction.options.forEach((opt, i) => fs.append(h("label", { class: "choice" }, h("input", { type: "radio", name, value: String(i) }), h("span", {}, opt))));
    const fb = h("div", { "aria-live": "polite" });
    const btn = h("button", { type: "button", class: "btn-sm" }, "Check my prediction");
    btn.addEventListener("click", () => {
      const sel = fs.querySelector("input:checked"); if (!sel) { fb.className = "feedback no"; fb.textContent = "Choose an answer first."; return; }
      const ok = Number(sel.value) === ex.prediction.answer;
      fb.className = "feedback " + (ok ? "ok" : "no"); fb.textContent = (ok ? "Correct. " : "Not quite. ") + ex.prediction.explanation + " Now run the starter code to see it happen.";
      progress.record("exercise:" + ex.id, { predicted: true, predictionCorrect: ok });
    });
    host.append(fs, btn, fb);
  }

  const panelHost = h("div"); host.append(panelHost);
  const hintBox = h("div", { class: "hints", "aria-live": "polite" });
  const solBox = h("div");
  let hintsShown = 0, testRuns = saved.testRuns || 0, revealed = !!saved.solutionRevealed;
  let saveTimer = null;
  const panel = createRunPanel(panelHost, {
    env: ex.env || "worker", code: saved.code != null ? saved.code : ex.starter, resetCode: ex.starter, html: ex.html, css: ex.css,
    filename: ex.filename || "main.js", label: "Exercise code: " + ex.title, downloadName: ex.id + ".js", base, showVisualize: true,
    onChange: () => { clearTimeout(saveTimer); saveTimer = setTimeout(() => progress.record("exercise:" + ex.id, { code: panel.code }), 600); },
    onReset: () => progress.record("exercise:" + ex.id, { code: ex.starter }),
  });
  // the generic Run button runs the code without tests; a separate Run Tests button checks behaviour
  const runTests = h("button", { type: "button", class: "primary" }, "✓ Run Tests");
  const hintBtn = h("button", { type: "button" }, "Show Hint (1 of " + ex.hints.length + ")");
  const solBtn = h("button", { type: "button", disabled: !revealed && testRuns < 1 }, "Reveal Solution");
  const nextA = ex.next ? h("a", { class: "btn", href: ex.next.href }, "Next Exercise →") : null;
  const bar = panelHost.querySelector(".runbar");
  bar.insertBefore(runTests, bar.children[1]); bar.insertBefore(hintBtn, bar.children[2]); bar.insertBefore(solBtn, bar.children[3]);
  if (nextA) bar.append(nextA);
  panelHost.after(hintBox, solBox);
  const zip = ex.zip ? h("p", { class: "small" }, h("a", { href: ex.zip, download: "" }, "Download the exercise folder (README, starter, solution, tests) as ZIP")) : null;
  if (zip) solBox.after(zip);
  if (!revealed) solBtn.title = "Available after you run the tests at least once";

  runTests.addEventListener("click", async () => {
    runTests.disabled = true;
    const r = await panel.run({ tests: ex.tests, testsTitle: "Tests" });
    runTests.disabled = false;
    testRuns++; solBtn.disabled = false; solBtn.title = "";
    const allPass = r.tests && r.tests.length && r.tests.every((t) => t.pass);
    const patch = { testRuns, code: panel.code, attempts: testRuns, lastScore: (r.tests || []).filter((t) => t.pass).length + "/" + (r.tests || []).length };
    if (allPass) {
      if (revealed) patch.passedWithSolution = true; else patch.passed = true;
      host.classList.add("passed"); status.className = "badge ok"; status.textContent = revealed ? "Passed (after viewing the solution)" : "Passed";
      toast(revealed ? "All tests pass. Try it again later without the solution to count it toward mastery." : "Exercise complete: all tests pass.");
    }
    progress.record("exercise:" + ex.id, patch);
  });
  hintBtn.addEventListener("click", () => {
    if (hintsShown >= ex.hints.length) return;
    const hint = ex.hints[hintsShown]; hintsShown++;
    const label = ["Hint 1 · Concept", "Hint 2 · Direction", "Hint 3 · Partial code"][hintsShown - 1];
    const d = h("div", { class: "hint" }, h("strong", {}, label + ": "));
    if (hintsShown === 3 && /\n/.test(hint)) d.append(h("pre", { class: "static-code" })), d.lastChild.innerHTML = highlight(hint, "js");
    else { const s = h("span"); s.innerHTML = inline(hint); d.append(s); }
    hintBox.append(d);
    hintBtn.textContent = hintsShown < ex.hints.length ? "Show Hint (" + (hintsShown + 1) + " of " + ex.hints.length + ")" : "All hints shown";
    hintBtn.disabled = hintsShown >= ex.hints.length;
    progress.record("exercise:" + ex.id, (c) => ({ hintsUsed: Math.max(c.hintsUsed || 0, hintsShown) }));
  });
  solBtn.addEventListener("click", () => {
    if (!revealed && !confirm("Reveal the solution now? Trying one more hint first usually helps you learn more. Passing after you reveal the solution does not count toward mastery.")) return;
    revealed = true; progress.record("exercise:" + ex.id, { solutionRevealed: true });
    solBox.innerHTML = "";
    const pre = h("pre", { class: "static-code", tabindex: "0", "aria-label": "Solution code" }); pre.innerHTML = highlight(ex.solution, "js");
    solBox.append(h("div", { class: "panel" }, h("h4", {}, "One possible solution"), h("p", { class: "small muted" }, ex.solutionNote || "Other solutions that pass the tests are equally valid. The tests check behaviour, not identical code."), pre,
      h("div", { class: "row" }, h("button", { type: "button", class: "btn-sm", onclick: () => { panel.code = ex.solution; announce("Solution loaded into the editor."); } }, "Load into editor"), h("button", { type: "button", class: "btn-sm", onclick: () => download(ex.id + "-solution.js", ex.solution, "text/javascript") }, "Download solution"))));
    solBtn.disabled = true;
  });
  if (saved.solutionRevealed) solBtn.disabled = false;
  return panel;
}
