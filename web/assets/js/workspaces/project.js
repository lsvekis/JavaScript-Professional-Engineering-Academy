// Project Studio: every stage keeps its own saved files, so loading one stage never overwrites another.
// Browser stages run index.html + style.css + the stage's scripts (in order) in a sandboxed preview;
// console stages run main.js in the worker. Tests come from the stage's tests.json.
import { Editor } from "../components/editor.js";
import { runJS, runDOM } from "../execution/client.js";
import { renderConsole, appendConsoleLine, renderError } from "../components/runpanel.js";
import { renderTests } from "../assessment/report.js";
import { h, announce, toast, download, inline } from "../core/dom.js";
import * as progress from "../core/progress.js";

const langOf = (f) => (f.endsWith(".html") ? "html" : f.endsWith(".css") ? "css" : "js");

/** Combine a stage's files into what the sandbox runs. Returns { html, css, js, map } where map turns a line of js into file:line. */
export function assemble(stage, files) {
  const scripts = stage.scripts || ["main.js"];
  let js = "", line = 1; const segs = [];
  for (const f of scripts) { const src = (files[f] || "").replace(/\s*$/, "\n"); segs.push({ file: f, start: line, lines: src.split("\n").length - 1 }); js += src; line += src.split("\n").length - 1; }
  const doc = files["index.html"] || "";
  const body = (/<body[^>]*>([\s\S]*)<\/body>/i.exec(doc) || [null, doc])[1].replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, "");
  const map = (n) => { const s = segs.find((x) => n >= x.start && n < x.start + x.lines); return s ? { file: s.file, line: n - s.start + 1 } : null; };
  return { html: body, css: files["style.css"] || "", js, map, segs };
}

export async function mount(host, data) {
  const P = data.project; if (!P) return;
  const key = (n) => "project:" + P.id + ":stage:" + n;
  const meta = (await progress.read("project:" + P.id)) || {};
  let cur = P.stages.find((s) => s.n === meta.lastStage) || P.stages[0];
  let files = {}, active = null, editors = {};
  host.innerHTML = "";
  const sel = h("select", { id: "stage-select" }, P.stages.map((s) => h("option", { value: String(s.n) }, "Stage " + s.n + ": " + s.title)));
  const prevB = h("button", { type: "button", class: "btn-sm" }, "◀ Previous stage"), nextB = h("button", { type: "button", class: "btn-sm" }, "Next stage ▶");
  const stateEl = h("span", { class: "badge" });
  const info = h("div", { class: "stage-info" });
  const tabs = h("div", { class: "filetabs", role: "tablist", "aria-label": "Stage files" });
  const edHost = h("div");
  const runB = h("button", { type: "button", class: "primary" }, "▶ Run App");
  const testB = h("button", { type: "button", class: "primary" }, "✓ Run Tests");
  const starterB = h("button", { type: "button", class: "btn-sm" }, "Reset to starter");
  const completeB = h("button", { type: "button", class: "btn-sm" }, "Explore finished stage");
  const dlB = h("button", { type: "button", class: "btn-sm" }, "Download current file");
  const zipA = h("a", { class: "btn btn-sm", download: "" }, "Download stage ZIP");
  const srcNote = h("p", { class: "tiny muted", "aria-live": "polite" });
  const frame = h("iframe", { class: "preview-frame", title: "Project preview (sandboxed)", sandbox: "allow-scripts allow-forms" });
  const frameWrap = h("div", {}, h("div", { class: "small muted" }, "App preview (sandboxed frame)"), frame);
  const consoleEl = h("div", { class: "console", tabindex: "0", "aria-label": "Console output" });
  const errEl = h("div"), testEl = h("div"), stateView = h("pre", { class: "static-code state-view", hidden: true, "aria-label": "Application state" });
  host.append(h("div", { class: "row toolbar" }, h("div", { class: "field" }, h("label", { for: "stage-select" }, "Stage"), sel), prevB, nextB, stateEl), info, tabs, edHost,
    h("div", { class: "runbar" }, runB, testB, h("span", { class: "spacer" }), starterB, completeB, dlB, zipA), srcNote, frameWrap, consoleEl, stateView, errEl, testEl);
  renderConsole(consoleEl, []);

  let saveT = null;
  const save = () => { clearTimeout(saveT); saveT = setTimeout(() => progress.record(key(cur.n), { files, source: "edited" }), 400); };
  function showFiles(src) {
    tabs.innerHTML = ""; edHost.innerHTML = ""; editors = {};
    const names = Object.keys(files);
    names.forEach((f, i) => {
      const b = h("button", { type: "button", role: "tab", "aria-selected": String(i === 0), id: "tab-" + f.replace(/\W/g, "-") }, f);
      tabs.append(b);
      const d = h("div", { role: "tabpanel", "aria-labelledby": b.id }); edHost.append(d);
      editors[f] = new Editor(d, { value: files[f], lang: langOf(f), filename: f, label: "Project file " + f, onRun: () => run(false), onChange: (v) => { files[f] = v; save(); } });
      if (i !== 0) { d.hidden = true; editors[f].helpEl.hidden = true; }
      b.addEventListener("click", () => select(f));
    });
    const first = workFile() in files ? workFile() : names[0]; select(first);
    srcNote.textContent = src;
  }
  function workFile() { const sc = cur.scripts || ["main.js"]; return sc.find((f) => f !== "app.js" && f !== "products.js") || sc[0]; }
  function select(f) {
    active = f;
    [...tabs.children].forEach((b) => b.setAttribute("aria-selected", String(b.textContent === f)));
    Object.entries(editors).forEach(([k, e]) => { e.host.hidden = k !== f; e.helpEl.hidden = k !== f; });
  }
  async function load(n, which) {
    cur = P.stages.find((s) => s.n === n) || P.stages[0];
    sel.value = String(cur.n); prevB.disabled = cur.n === P.stages[0].n; nextB.disabled = cur.n === P.stages.at(-1).n;
    zipA.href = cur.zip;
    const saved = which ? null : await progress.read(key(cur.n));
    files = which === "complete" ? { ...cur.complete } : saved && saved.files ? { ...saved.files } : { ...cur.starter };
    const ls = (cur.lessons || []);
    info.innerHTML = "";
    const steps = h("ol", { class: "small" }); cur.steps.forEach((s) => { const li = h("li"); li.innerHTML = inline(s); steps.append(li); });
    const goal = h("p"); goal.innerHTML = "<strong>Goal:</strong> " + inline(cur.goal);
    info.append(h("h3", {}, "Stage " + cur.n + " of " + P.stages.length + ": " + cur.title), goal, steps,
      h("p", { class: "small muted" }, "Concepts: " + (cur.concepts || []).join(", ") + (ls.length ? " · Related lessons: " + ls.map((l) => "Lesson " + Number(l.split("-")[1])).join(", ") : "") + " · " + (cur.env === "dom" ? "Runs as a browser page" : "Runs in the console")));
    frameWrap.hidden = cur.env !== "dom";
    renderConsole(consoleEl, []); errEl.innerHTML = ""; testEl.innerHTML = ""; stateView.hidden = true;
    showFiles(which === "complete" ? "Showing the finished version of this stage. Your own files are kept: choose the stage again to return to them." : saved && saved.files ? "Your saved files for this stage (stored in this browser)." : "Starter files for this stage.");
    const st = (await progress.read("project:" + P.id)) || {};
    const passed = st.stages && st.stages[cur.n];
    stateEl.className = "badge " + (passed ? "ok" : ""); stateEl.textContent = passed ? "Stage tests passed" : "Stage not passed yet";
    progress.record("project:" + P.id, { lastStage: cur.n });
    if (which === "complete") run(false);
  }
  function locate(err, A) {
    if (err && err.line && A.map) { const m = A.map(err.line); if (m) { err = { ...err, message: err.message, line: m.line, file: m.file }; if (editors[m.file]) { select(m.file); editors[m.file].mark("error", m.line); } } }
    renderError(errEl, err);
    if (err && err.file) errEl.querySelector("h4")?.append(" in " + err.file);
  }
  async function run(withTests) {
    Object.values(editors).forEach((e) => e.mark());
    const T = withTests ? (cur.tests.tests || []) : [];
    runB.disabled = testB.disabled = true;
    let r; const A = assemble(cur, files);
    try {
      if (cur.env === "dom") {
        renderConsole(consoleEl, []);
        r = await runDOM(frame, A, { tests: T, inspect: cur.inspect || null, storage: null, onLine: (l) => appendConsoleLine(consoleEl, l), onInspect: (m) => { stateView.hidden = false; stateView.textContent = "state = " + (m.json || m.value); } });
      } else r = await runJS(A.js, { tests: T });
    } finally { runB.disabled = testB.disabled = false; }
    renderConsole(consoleEl, r.output || []); locate(r.error, A);
    let results = r.tests || [];
    if (withTests && cur.tests.logicTests) {
      const logic = (cur.scripts || []).filter((f) => f !== "app.js");
      const code = assemble({ scripts: logic }, files).js;
      const lr = await runJS(code, { tests: cur.tests.logicTests });
      results = lr.tests.map((t) => ({ ...t, name: "Logic: " + t.name })).concat(results);
    }
    if (withTests) {
      const sum = renderTests(testEl, results, { title: "Stage " + cur.n + " tests" });
      const all = results.length && results.every((t) => t.pass);
      if (all) {
        const st = (await progress.read("project:" + P.id)) || {};
        const stages = Object.assign({}, st.stages, { [cur.n]: true });
        const done = P.stages.every((s) => stages[s.n]);
        await progress.record("project:" + P.id, { stages, passed: done || !!st.passed, finalPassed: !!stages[P.stages.at(-1).n] });
        stateEl.className = "badge ok"; stateEl.textContent = "Stage tests passed";
        toast(done ? "Every stage passes. Project complete!" : "Stage " + cur.n + " passes.");
      }
      announce((results.filter((t) => t.pass).length) + " of " + results.length + " tests pass.");
      return { r, results, all };
    }
    testEl.innerHTML = "";
    announce("App ran." + (r.error ? " Error: " + r.error.name : ""));
    return { r };
  }
  sel.addEventListener("change", () => load(Number(sel.value)));
  prevB.addEventListener("click", () => load(cur.n - 1)); nextB.addEventListener("click", () => load(cur.n + 1));
  runB.addEventListener("click", () => run(false)); testB.addEventListener("click", () => run(true));
  starterB.addEventListener("click", async () => { await progress.store.del(key(cur.n)); load(cur.n, "starter"); announce("Stage " + cur.n + " reset to its starter files."); });
  completeB.addEventListener("click", () => load(cur.n, "complete"));
  dlB.addEventListener("click", () => download(active, files[active], langOf(active) === "js" ? "text/javascript" : "text/" + langOf(active)));
  await load(cur.n);
  host.jspaStudio = { load, run, get files() { return files; } };
}
