// Playground: console mode (worker) or browser page mode (HTML/CSS/JS preview). Autosaves to this browser.
import { createRunPanel } from "../components/runpanel.js";
import { h, announce, toast, copyText } from "../core/dom.js";
import * as progress from "../core/progress.js";

const DOM_START = { html: '<h1 id="title">Hello</h1>\n<button id="btn">Click me</button>\n<p id="out"></p>\n', css: "body { font-family: system-ui; }\nbutton { padding: .5em 1em; }\n", js: 'const out = document.querySelector("#out");\nlet clicks = 0;\ndocument.querySelector("#btn").addEventListener("click", () => {\n  clicks++;\n  out.textContent = "Clicked " + clicks + " times";\n  console.log("click", clicks);\n});\n' };
const enc = (s) => btoa(unescape(encodeURIComponent(s)));
const dec = (s) => decodeURIComponent(escape(atob(s)));

export async function mount(host, data, { base }) {
  const saved = (await progress.read("playground")) || {};
  let mode = saved.mode || "worker";
  let files = { worker: saved.worker || { js: "// Write JavaScript and press Run Code.\nconst items = [25, 40, 15];\nconst total = items.reduce((sum, p) => sum + p, 0);\nconsole.log(\"Total:\", total);\n" }, dom: saved.dom || DOM_START };
  const m = /#code=([^&]+)/.exec(location.hash);
  if (m) { try { files.worker = { js: dec(decodeURIComponent(m[1])) }; mode = "worker"; } catch (e) {} }
  host.innerHTML = "";
  const modeSel = h("select", { id: "pg-mode" }, h("option", { value: "worker" }, "Console (JavaScript only)"), h("option", { value: "dom" }, "Browser page (HTML, CSS, JavaScript)"));
  const starterSel = h("select", { id: "pg-starter" }, h("option", { value: "" }, "Load an example…"), (data.starters || []).map((s) => h("option", { value: s.id }, s.id + " · " + s.title)));
  const share = h("button", { type: "button", class: "btn-sm" }, "Copy share link");
  const stage = h("div");
  host.append(h("div", { class: "row toolbar" }, h("div", { class: "field" }, h("label", { for: "pg-mode" }, "Mode"), modeSel), h("div", { class: "field" }, h("label", { for: "pg-starter" }, "Examples"), starterSel), share, h("span", { class: "tiny muted", id: "pg-saved", "aria-live": "polite" }, "")), stage);
  const savedEl = host.querySelector("#pg-saved");
  let panel; let t = null;
  const save = () => { clearTimeout(t); t = setTimeout(async () => { await progress.record("playground", { mode, worker: files.worker, dom: files.dom }); savedEl.textContent = "Saved in this browser"; }, 400); };
  function build() {
    modeSel.value = mode; starterSel.disabled = mode !== "worker";
    const f = files[mode];
    panel = createRunPanel(stage, { env: mode, code: f.js, html: f.html || "", css: f.css || "", filename: mode === "dom" ? "app.js" : "main.js", label: "Playground code", base, downloadName: mode === "dom" ? "app.js" : "playground.js",
      onChange: (k, v) => { files[mode][k] = v; savedEl.textContent = "Saving…"; save(); },
      onResult: () => progress.record("playground", { mode, worker: files.worker, dom: files.dom }) });
  }
  modeSel.addEventListener("change", () => { mode = modeSel.value; build(); save(); announce(modeSel.selectedOptions[0].textContent + " mode"); });
  starterSel.addEventListener("change", () => { const s = (data.starters || []).find((x) => x.id === starterSel.value); if (!s) return; files.worker = { js: s.code }; build(); save(); toast("Loaded " + s.id); });
  share.addEventListener("click", () => { if (mode !== "worker") return toast("Share links work in Console mode."); const u = location.origin + location.pathname + "#code=" + encodeURIComponent(enc(files.worker.js)); copyText(u); });
  build();
  return panel;
}
