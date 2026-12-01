// Home page: the three-minute first mission. Each step is checked against a real run of the learner's code.
import { createRunPanel } from "../components/runpanel.js";
import { h, announce } from "../core/dom.js";
import * as progress from "../core/progress.js";

const START = 'console.log("Hello! I am writing JavaScript.");\n';
export const STEPS = [
  { title: "Run the code", hint: "Press Run Code (or Ctrl+Enter in the editor).", check: (r) => !r.error && r.output.some((l) => /Hello/.test(l.text)) },
  { title: "Change the message", hint: "Edit the text between the quotes, for example add your name, and run again.", check: (r) => !r.error && r.output.length >= 1 && r.output[0].text !== "Hello! I am writing JavaScript." },
  { title: "Print a second line", hint: 'Add a new line: console.log("Second line"); and run.', check: (r) => !r.error && r.output.length >= 2 },
  { title: "Let JavaScript calculate", hint: "Add console.log(25 * 2 + 40); without quotes around the numbers.", check: (r, code) => !r.error && /console\.log\(\s*[\d(][^"'`]*[-+*/][^"'`]*\)/.test(code) && r.output.some((l) => /^-?\d+(\.\d+)?$/.test(l.text)) },
  { title: "Store a value in a variable", hint: "Add const price = 25; then console.log(price * 2);", check: (r, code) => !r.error && /\b(let|const)\s+[A-Za-z_$][\w$]*\s*=/.test(code) },
  { title: "Break it on purpose", hint: "Delete one closing quote or bracket and run. Read the error: it names the problem and the line.", check: (r) => !!r.error },
  { title: "Fix it", hint: "Put the missing character back and run. Debugging is exactly this: read, locate, change, run.", check: (r) => !r.error && r.output.length >= 1 },
];

export async function mount(host, data, { base }) {
  const saved = (await progress.read("mission")) || {};
  let step = Math.min(saved.step || 0, STEPS.length);
  host.innerHTML = "";
  const list = h("ol", { class: "mission-steps" });
  const status = h("p", { class: "feedback", "aria-live": "polite" });
  const runHost = h("div");
  host.append(h("div", { class: "mission-grid" }, h("div", {}, list, status), runHost));
  const panel = createRunPanel(runHost, { code: saved.code || START, label: "Mission code", filename: "mission.js", base, showVisualize: false,
    onChange: (k, v) => progress.record("mission", { code: v }),
    onResult: (r) => {
      if (step >= STEPS.length) return;
      if (STEPS[step].check(r, panel.code)) { step++; progress.record("mission", { step, done: step >= STEPS.length }); announce(step >= STEPS.length ? "Mission complete." : "Step done. Next: " + STEPS[step].title); draw(); }
      else draw("Not yet: " + STEPS[step].hint);
    },
  });
  function draw(fail) {
    list.innerHTML = "";
    STEPS.forEach((s, i) => list.append(h("li", { class: i < step ? "done" : i === step ? "current" : "", "aria-current": i === step ? "step" : null }, h("strong", {}, s.title), i === step ? h("span", { class: "small" }, " · " + s.hint) : i < step ? h("span", { class: "tiny" }, " ✓ done") : null)));
    status.innerHTML = "";
    if (step >= STEPS.length) { status.className = "feedback ok"; status.append(h("strong", {}, "Mission complete. "), "You ran, changed, calculated, stored, broke and fixed JavaScript. ", h("a", { href: base + "lessons/lesson-001-what-is-javascript/" }, "Continue with Lesson 1 →")); }
    else if (fail) { status.className = "feedback no"; status.textContent = fail; }
    else { status.className = "feedback"; status.textContent = "Step " + (step + 1) + " of " + STEPS.length + ": " + STEPS[step].title + "."; }
  }
  draw();
  return panel;
}
