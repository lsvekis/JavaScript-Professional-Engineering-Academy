// app.js · builds the tool picker and each tool's options from the registry, shows output, history, pipelines and share codes. You write this file.

const $ = (id) => document.querySelector("#" + id);
let current = "case";
let history = [];

// The tool picker, built from the registry.
function renderPicker() {
  $("tool").replaceChildren(...registry.list().map((t) => Object.assign(document.createElement("option"), { value: t.id, textContent: t.name })));
  $("tool").value = current;
}

// Controls generated from the tool's option descriptions.
function renderOptions() {
  const tool = registry.get(current);
  $("tool-desc").textContent = tool.description;
  $("options").replaceChildren(...tool.options.map((o) => {
    const wrap = Object.assign(document.createElement("div"), { className: "field" });
    let control;
    if (o.choices) {
      control = document.createElement("select");
      control.append(...o.choices.map((c) => Object.assign(document.createElement("option"), { value: c, textContent: c })));
    } else if (o.multiline) {
      control = Object.assign(document.createElement("textarea"), { rows: 4 });
    } else {
      control = Object.assign(document.createElement("input"), { autocomplete: "off" });
    }
    control.id = "opt-" + o.name;
    control.dataset.option = o.name;
    wrap.append(Object.assign(document.createElement("label"), { htmlFor: control.id, textContent: o.label }), control);
    return wrap;
  }));
}

// Reads the current option values.
function readOptions() {
  return Object.fromEntries([...$("options").querySelectorAll("[data-option]")].map((c) => [c.dataset.option, c.value]));
}

// Runs the current tool.
function runCurrent() {
  const options = readOptions();
  const r = registry.run(current, $("input").value, options);
  $("tool-error").textContent = r.ok ? "" : r.error;
  $("output").textContent = r.ok ? r.output : "";
  $("info").textContent = r.ok ? r.info : "";
  if (r.ok) addHistory({ tool: current, input: $("input").value, options });
}

// Tool, option and input events.
function bindTool() {
  $("tool").addEventListener("change", () => {
    current = $("tool").value;
    renderOptions();
    runCurrent();
  });
  $("run").addEventListener("click", runCurrent);
  $("options").addEventListener("change", runCurrent);
  $("options").addEventListener("input", runCurrent);
  $("input").addEventListener("input", runCurrent);
}

// Remembers recent runs.
function addHistory(entry) {
  // TODO (stage 2): put the run first in history unless it equals the latest one; keep 5; renderHistory
}

// The history list.
function renderHistory() {
  // TODO (stage 2): a button per entry '<tool>: <first 30 characters of input>' (data-history = index)
}

// Reopens a run (from history or a share code).
function restore(entry) {
  // TODO (stage 2): set current, the picker, the input and every option control from a { tool, input, options } entry; then runCurrent
}

// History clicks.
function bindHistory() {
  // TODO (stage 2): clicks on history buttons restore that entry
}

// Pipelines.
function bindPipeline() {
  // TODO (stage 3): Run pipeline: runPipeline(registry, #pipeline, #input) in try/catch; a li per step '1. case: parse-http-response' or '2. base64 failed: …'; the final output goes to #output
}

// Share codes.
function bindShare() {
  // TODO (stage 3): Create share code → encodeShare into #share-code; Open → decodeShare(#load-code) then restore, with 'Opened <tool name>.' or the error in #share-status
}

renderPicker();
renderOptions();
bindTool();
bindHistory();
bindPipeline();
bindShare();
runCurrent();
