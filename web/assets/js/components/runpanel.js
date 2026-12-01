// RunPanel: editor + run controls + console + error explanation (+ optional tests) for one piece of code.
import { Editor } from "./editor.js";
import { runJS, runDOM } from "../execution/client.js";
import { explainError } from "./errors.js";
import { renderTests } from "../assessment/report.js";
import { h, announce, copyText, download } from "../core/dom.js";

export function renderConsole(host, output, { title = "Console output" } = {}) {
  host.innerHTML = "";
  const head = h("div", { class: "console-head" }, h("span", {}, title), h("span", {}, output.length + (output.length === 1 ? " line" : " lines")));
  const ol = h("ol");
  if (!output.length) host.append(head, h("div", { class: "empty" }, "No output. Use console.log(...) to print values."));
  else { output.forEach((l) => ol.append(h("li", { class: l.level }, l.text))); host.append(head, ol); }
}
export function appendConsoleLine(host, line) {
  let ol = host.querySelector("ol"); if (!ol) { host.querySelector(".empty")?.remove(); ol = h("ol"); host.append(ol); }
  ol.append(h("li", { class: line.level }, line.text)); host.scrollTop = host.scrollHeight;
}

export function renderError(host, err) {
  host.innerHTML = ""; if (!err) return;
  const ex = explainError(err);
  const box = h("div", { class: "errbox", role: "alert" },
    h("h4", {}, err.name + (err.line ? " on line " + err.line : "") + (err.phase === "syntax" ? " (nothing ran)" : "")),
    h("p", {}, h("code", {}, err.message)));
  const btn = h("button", { type: "button", class: "btn-sm", "aria-expanded": "false" }, "Explain Error");
  const more = h("div", { hidden: true },
    h("p", {}, h("strong", {}, ex.title + ". "), ex.say), h("p", {}, h("strong", {}, "Try this: "), ex.fix),
    h("ol", {}, ex.plan.map((s) => h("li", {}, s))));
  btn.addEventListener("click", () => { const open = more.hidden; more.hidden = !open; btn.setAttribute("aria-expanded", String(open)); });
  box.append(btn, more); host.append(box);
}

export function createRunPanel(host, opts) {
  const o = Object.assign({ env: "worker", code: "", html: "", css: "", tests: null, filename: "main.js", label: "JavaScript code", resetCode: null, showVisualize: true, showDownload: true, showCopy: true, runLabel: "Run Code", testsTitle: "Tests" }, opts);
  host.classList.add("runbox"); host.innerHTML = "";
  const state = { result: null, storage: o.storage || null };
  const files = { js: o.code, html: o.html, css: o.css };
  const resetFiles = { js: o.resetCode != null ? o.resetCode : o.code, html: o.html, css: o.css };
  let editors = {};
  const edWrap = h("div");
  host.append(edWrap);
  const mk = (lang, key, filename, label) => { const d = h("div"); edWrap.append(d); editors[key] = new Editor(d, { value: files[key], lang, filename, label, onRun: () => api.run(), onChange: (v) => { files[key] = v; o.onChange && o.onChange(key, v); } }); return d; };
  if (o.env === "dom") {
    const tabs = h("div", { class: "filetabs", role: "tablist", "aria-label": "Files" });
    edWrap.append(tabs);
    const panes = {};
    [["js", "js", o.filename || "app.js", "JavaScript"], ["html", "html", "index.html", "HTML"], ["css", "css", "style.css", "CSS"]].forEach(([key, lang, fn, lbl], i) => {
      if (key !== "js" && !files[key]) return;
      const b = h("button", { type: "button", role: "tab", "aria-selected": i === 0 ? "true" : "false" }, fn);
      tabs.append(b);
      const pane = mk(lang, key, fn, lbl + " code: " + fn); const help = pane.nextElementSibling;
      panes[key] = [pane, help];
      if (i !== 0) { pane.hidden = true; help.hidden = true; }
      b.addEventListener("click", () => { tabs.querySelectorAll("button").forEach((x) => x.setAttribute("aria-selected", String(x === b))); Object.entries(panes).forEach(([k, [p, hp]]) => { p.hidden = hp.hidden = k !== key; }); });
    });
  } else mk("js", "js", o.filename, o.label);

  const runBtn = h("button", { type: "button", class: "primary" }, "▶ " + o.runLabel);
  const bar = h("div", { class: "runbar" }, runBtn);
  if (o.extraButtons) o.extraButtons.forEach((b) => bar.append(b));
  bar.append(h("span", { class: "spacer" }));
  const resetBtn = h("button", { type: "button", class: "btn-sm" }, "Reset");
  bar.append(resetBtn);
  if (o.showCopy) bar.append(h("button", { type: "button", class: "btn-sm", onclick: () => copyText(files.js) }, "Copy Code"));
  if (o.showDownload) bar.append(h("button", { type: "button", class: "btn-sm", onclick: () => download(o.downloadName || o.filename || "main.js", files.js, "text/javascript") }, "Download Source"));
  if (o.showVisualize && o.env === "worker") bar.append(h("a", { class: "btn btn-sm", href: (o.base || "") + "visualizer/#code=" + encodeURIComponent(btoa(unescape(encodeURIComponent(files.js)))), onclick: (e) => { e.currentTarget.href = (o.base || "") + "visualizer/#code=" + encodeURIComponent(btoa(unescape(encodeURIComponent(files.js)))); } }, "Visualize"));
  host.append(bar);
  let frame = null;
  if (o.env === "dom") { frame = h("iframe", { class: "preview-frame", title: "Preview of the result (sandboxed)", sandbox: "allow-scripts allow-forms" }); host.append(h("div", { class: "small muted" }, "Preview (runs in a sandboxed frame)"), frame); }
  const consoleEl = h("div", { class: "console", tabindex: "0", "aria-label": "Console output" });
  renderConsole(consoleEl, []);
  const errEl = h("div"); const testEl = h("div", { "aria-live": "off" });
  host.append(consoleEl, errEl, testEl);
  resetBtn.addEventListener("click", () => { Object.keys(editors).forEach((k) => { editors[k].value = resetFiles[k] || ""; files[k] = resetFiles[k] || ""; editors[k].mark(); }); renderConsole(consoleEl, []); errEl.innerHTML = ""; testEl.innerHTML = ""; o.onReset && o.onReset(); announce("Code reset to the starting version."); });

  const api = {
    editors, files, frame, consoleEl, state,
    get code() { return files.js; },
    set code(v) { files.js = v; editors.js.value = v; },
    setFiles(f) { Object.assign(files, f); Object.keys(editors).forEach((k) => { if (f[k] != null) editors[k].value = f[k]; }); },
    setResetFiles(f) { Object.assign(resetFiles, f); },
    async run({ tests = o.tests, testsTitle = o.testsTitle } = {}) {
      runBtn.disabled = true; runBtn.textContent = "Running…";
      Object.values(editors).forEach((e) => e.mark());
      let r;
      try {
        if (o.env === "dom") {
          renderConsole(consoleEl, []);
          // Test runs start from the panel's initial storage and do not keep what they write, so a test that
          // saves a value (for example a returning visitor) cannot change the result of the next run.
          const testing = !!(tests && tests.length);
          r = await runDOM(frame, files, { tests: tests || [], inspect: o.inspect, storage: testing ? (o.storage || null) : state.storage, onLine: (l) => appendConsoleLine(consoleEl, l), onInspect: o.onInspect, onStorage: (name, data) => { if (testing) return; state.storage = state.storage || {}; state.storage[name] = data; o.onStorage && o.onStorage(name, data); } });
        } else r = await runJS(files.js, { tests: tests || [], settleMs: o.settleMs });
      } finally { runBtn.disabled = false; runBtn.textContent = "▶ " + o.runLabel; }
      state.result = r;
      renderConsole(consoleEl, r.output || []);
      renderError(errEl, r.error);
      if (r.error && r.error.line) editors.js.mark("error", r.error.line);
      let summary = null;
      if (tests && tests.length) summary = renderTests(testEl, r.tests, { title: testsTitle }); else testEl.innerHTML = "";
      if (!tests || !tests.length) announce("Run finished. " + (r.output || []).length + " lines of output" + (r.error ? ". Error: " + r.error.name + ": " + r.error.message : "."));
      o.onResult && o.onResult(r, summary);
      return r;
    },
  };
  runBtn.addEventListener("click", () => api.run());
  return api;
}
