// Execution stepper: runs code with tracing turned on and lets the learner move through the recorded
// steps (line, variables per scope, call stack, console output so far). Used by the Visualizer
// workspace and the Variable value explorer learning object.
import { Editor } from "./editor.js";
import { runJS } from "../execution/client.js";
import { renderConsole, renderError } from "./runpanel.js";
import { h, announce } from "../core/dom.js";

export function mountStepper(host, { code = "", label = "Code to visualize", onCode = null, compact = false } = {}) {
  host.innerHTML = ""; host.classList.add("stepper");
  const edHost = h("div"); host.append(edHost);
  const ed = new Editor(edHost, { value: code, label, filename: "main.js", onRun: () => run(), onChange: (v) => onCode && onCode(v) });
  const runBtn = h("button", { type: "button", class: "primary" }, "▶ Run and record steps");
  const back = h("button", { type: "button", class: "btn-sm", disabled: true }, "◀ Back");
  const fwd = h("button", { type: "button", class: "btn-sm", disabled: true }, "Step ▶");
  const play = h("button", { type: "button", class: "btn-sm", disabled: true }, "Play");
  const slider = h("input", { type: "range", min: "0", max: "0", value: "0", disabled: true, "aria-label": "Step number" });
  const pos = h("span", { class: "small muted", "aria-live": "polite" }, "Run the code to record its steps.");
  host.append(h("div", { class: "runbar" }, runBtn, back, fwd, play, slider, pos));
  const lineInfo = h("p", { class: "small" });
  const scopesEl = h("div", { class: "scopes" });
  const stackEl = h("ol", { class: "stack" });
  const consoleEl = h("div", { class: "console", tabindex: "0", "aria-label": "Console output up to this step" });
  const errEl = h("div");
  renderConsole(consoleEl, []);
  host.append(lineInfo, h("div", { class: compact ? "" : "grid-2" },
    h("section", { class: "panel" }, h("h3", {}, "Variables"), scopesEl),
    h("section", { class: "panel" }, h("h3", {}, "Call stack"), stackEl, h("p", { class: "tiny muted" }, "The function running now is at the top. An empty stack means the main program is running."))),
  consoleEl, errEl);
  let trace = [], output = [], i = 0, timer = null, prev = null;

  function show(n) {
    i = Math.max(0, Math.min(n, trace.length - 1)); const s = trace[i]; prev = trace[i - 1] || null;
    if (!s) return;
    slider.value = String(i);
    pos.textContent = "Step " + (i + 1) + " of " + trace.length + (s.end ? " · program finished" : " · about to run line " + s.line);
    lineInfo.innerHTML = "";
    if (s.end) { lineInfo.append(h("strong", {}, "The program has finished."), " These are the final values."); ed.mark(); }
    else { lineInfo.append(h("strong", {}, "Next line: " + s.line + " "), h("code", {}, (ed.value.split("\n")[s.line - 1] || "").trim())); ed.mark("hl", s.line); }
    scopesEl.innerHTML = "";
    const before = prev ? Object.fromEntries(prev.scopes.flatMap((sc) => sc.vars.map((v) => [sc.name + ":" + v.name, v.value]))) : {};
    s.scopes.slice().reverse().forEach((sc) => {
      const box = h("div", { class: "scope" }, h("div", { class: "scope-name" }, sc.name === "global" ? "Global scope" : sc.name));
      if (!sc.vars.length) box.append(h("p", { class: "tiny muted" }, "No variables yet."));
      sc.vars.forEach((v) => {
        const changed = prev && before[sc.name + ":" + v.name] !== undefined && before[sc.name + ":" + v.name] !== v.value;
        box.append(h("div", { class: "var" + (changed ? " changed" : "") + (v.type === "tdz" ? " tdz" : "") }, h("span", { class: "vname" }, v.name), h("span", { class: "vval mono" }, v.value), h("span", { class: "vtype tiny muted" }, v.type === "tdz" ? "not initialized" : v.type)));
      });
      scopesEl.append(box);
    });
    stackEl.innerHTML = "";
    const st = s.stack.slice().reverse();
    if (!st.length) stackEl.append(h("li", { class: "muted" }, "main program"));
    else { st.forEach((f) => stackEl.append(h("li", {}, f))); stackEl.append(h("li", { class: "muted" }, "main program")); }
    renderConsole(consoleEl, output.slice(0, s.out), { title: "Console output so far" });
    back.disabled = i === 0; fwd.disabled = i >= trace.length - 1;
  }
  async function run() {
    stop(); runBtn.disabled = true;
    const r = await runJS(ed.value, { trace: true });
    runBtn.disabled = false;
    trace = (r.trace || []).filter(Boolean); output = r.output || [];
    renderError(errEl, r.error);
    if (!trace.length) { pos.textContent = r.error ? "No steps recorded: the code did not start." : "No steps recorded."; [back, fwd, play, slider].forEach((b) => (b.disabled = true)); renderConsole(consoleEl, output); return r; }
    // a final pseudo-step shows the finished program
    const last = trace[trace.length - 1];
    trace.push({ line: last.line, stack: [], scopes: last.scopes, out: output.length, end: true });
    slider.max = String(trace.length - 1); [slider, play].forEach((b) => (b.disabled = false));
    show(0);
    announce("Recorded " + trace.length + " steps. Use Step to move forward.");
    return r;
  }
  function stop() { if (timer) { clearInterval(timer); timer = null; play.textContent = "Play"; } }
  runBtn.addEventListener("click", run);
  fwd.addEventListener("click", () => show(i + 1));
  back.addEventListener("click", () => show(i - 1));
  slider.addEventListener("input", () => show(Number(slider.value)));
  play.addEventListener("click", () => {
    if (timer) return stop();
    play.textContent = "Pause";
    timer = setInterval(() => { if (i >= trace.length - 1) return stop(); show(i + 1); }, 700);
  });
  return { editor: ed, run, get trace() { return trace; }, setCode(c) { ed.value = c; } };
}
