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
  const same = history[0] && JSON.stringify(history[0]) === JSON.stringify(entry);
  if (!same) history = [entry, ...history].slice(0, 5);
  renderHistory();
}

// The history list.
function renderHistory() {
  $("history").replaceChildren(...history.map((h, i) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: h.tool + ": " + h.input.slice(0, 30) });
    b.dataset.history = String(i);
    li.append(b);
    return li;
  }));
}

// Reopens a run (from history or a share code).
function restore(entry) {
  current = entry.tool;
  $("tool").value = current;
  renderOptions();
  $("input").value = entry.input;
  for (const [name, value] of Object.entries(entry.options)) {
    const c = $("options").querySelector('[data-option="' + name + '"]');
    if (c) c.value = value;
  }
  runCurrent();
}

// History clicks.
function bindHistory() {
  $("history").addEventListener("click", (event) => {
    const b = event.target.closest("[data-history]");
    if (b) restore(history[Number(b.dataset.history)]);
  });
}

// Pipelines.
function bindPipeline() {
  $("run-pipeline").addEventListener("click", () => {
    try {
      const r = runPipeline(registry, $("pipeline").value, $("input").value);
      $("pipeline-steps").replaceChildren(...r.steps.map((s) => Object.assign(document.createElement("li"), { textContent: s.ok ? s.tool + ": " + s.output : s.tool + " failed: " + s.error })));
      $("output").textContent = r.output;
      $("tool-error").textContent = r.ok ? "" : "The pipeline stopped at " + r.steps[r.steps.length - 1].tool + ".";
    } catch (error) {
      $("tool-error").textContent = error.message;
    }
  });
}

// Share codes.
function bindShare() {
  $("share").addEventListener("click", () => {
    $("share-code").value = encodeShare(current, $("input").value, readOptions());
    $("share-status").textContent = "Share code created.";
  });
  $("load").addEventListener("click", () => {
    try {
      const entry = decodeShare($("load-code").value, registry);
      restore(entry);
      $("share-status").textContent = "Opened " + registry.get(entry.tool).name + ".";
    } catch (error) {
      $("share-status").textContent = error.message;
    }
  });
}

renderPicker();
renderOptions();
bindTool();
bindHistory();
bindPipeline();
bindShare();
runCurrent();
