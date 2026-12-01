// Portfolio: demonstrated work from this browser's progress store, the learner's own applications,
// README export and progress export/import. Nothing leaves the browser unless the learner downloads it.
import { h, announce, toast, download } from "../core/dom.js";
import { loadCurriculum } from "../core/ui.js";
import * as progress from "../core/progress.js";

export function buildReadme({ name, lessons, exercises, debug, projects, skills, apps }) {
  const L = [];
  L.push("# " + (name || "My") + " JavaScript portfolio", "", "Learning record from the JavaScript Professional Engineering Academy (https://discoveryvip.com/javascript-professional-academy/).", "This is a record of demonstrated learning, not an accredited certification.", "");
  L.push("## Skills", "", ...skills.map((s) => "- " + s.title + ": " + progress.STATE_LABEL[s.state]), "");
  L.push("## Lessons", "", ...lessons.map((l) => "- Lesson " + l.number + ": " + l.title + " (" + progress.STATE_LABEL[l.state] + ")"), "");
  L.push("## Exercises passed (" + exercises.length + ")", "", ...exercises.map((x) => "- " + x.id + ": " + x.title), "");
  L.push("## Debugging investigations solved (" + debug.length + ")", "", ...debug.map((d) => "- " + d.title), "");
  L.push("## Projects", "", ...(projects.length ? projects.map((p) => "- " + p.title + ": " + p.stagesPassed + " of " + p.stages + " stages pass" + (p.passed ? " (complete)" : "")) : ["- None yet"]), "");
  if (apps.length) L.push("## My applications", "", ...apps.map((a) => "- **" + a.title + "**" + (a.url ? " (" + a.url + ")" : "") + (a.description ? ": " + a.description : "")), "");
  return L.join("\n");
}

export async function mount(host, data, { base = "" } = {}) {
  const c = await loadCurriculum();
  async function draw() {
    const d = await progress.store.all();
    const avail = c.lessons.filter((l) => l.available);
    const lessons = avail.map((l) => ({ ...l, state: progress.computeLessonState(l, d).state }));
    const exercises = Object.values(data.exerciseIndex || {}).filter((x) => (d["exercise:" + x.id] || {}).passed);
    const debug = (data.debuggingIndex || []).filter((x) => (d["debug:" + x.id] || {}).solved);
    const projects = c.projects.filter((p) => p.available && d["project:" + p.id]).map((p) => { const s = d["project:" + p.id]; return { title: "Project " + p.number + ": " + p.title, url: p.url, stagesPassed: Object.keys(s.stages || {}).length, stages: p.id === "project-09" ? 10 : 3, passed: !!s.passed }; });
    const sk = progress.skillStates(c.lessons, c.skills, d);
    const skills = Object.values(sk);
    const apps = (d["portfolio:apps"] || {}).items || [];
    const name = (d["portfolio:profile"] || {}).name || "";
    const mode = await progress.store.storageMode();
    host.innerHTML = "";
    const count = (s) => lessons.filter((l) => l.state === s).length;
    host.append(h("div", { class: "grid stats" },
      ...[["Lessons demonstrated", count("demonstrated") + count("mastered") + " / " + lessons.length], ["Exercises passed", exercises.length + " / " + Object.keys(data.exerciseIndex || {}).length], ["Investigations solved", debug.length + " / " + (data.debuggingIndex || []).length], ["Project stages passed", projects.reduce((a, p) => a + p.stagesPassed, 0)]].map(([k, v]) => h("div", { class: "card stat" }, h("span", { class: "small muted" }, k), h("strong", { class: "big" }, String(v))))));
    if (mode !== "indexeddb") host.append(h("p", { class: "note warn" }, mode === "memory" ? "This browser is blocking storage, so progress lasts only until you close the tab. Export it to keep it." : "Progress is stored in localStorage because IndexedDB is unavailable."));
    host.append(h("section", { class: "panel" }, h("h2", {}, "Skills"), h("ul", { class: "skill-list" }, skills.map((s) => h("li", {}, h("i", { class: "state-dot", "data-s": s.state }), s.title + " · ", h("span", { class: "small muted" }, progress.STATE_LABEL[s.state]))))));
    host.append(h("section", { class: "panel" }, h("h2", {}, "Lessons"), h("ul", {}, lessons.map((l) => h("li", {}, h("i", { class: "state-dot", "data-s": l.state }), h("a", { href: base + l.url }, "Lesson " + l.number + ": " + l.title), " · " + progress.STATE_LABEL[l.state])))));
    host.append(h("div", { class: "grid-2" },
      h("section", { class: "panel" }, h("h2", {}, "Exercises passed"), exercises.length ? h("ul", { class: "small" }, exercises.map((x) => h("li", {}, x.id + ": " + x.title))) : h("p", { class: "muted" }, "None yet. Exercises count when all of their tests pass.")),
      h("section", { class: "panel" }, h("h2", {}, "Investigations and projects"), h("ul", { class: "small" }, debug.map((x) => h("li", {}, "Solved: " + x.title)), projects.map((p) => h("li", {}, p.title + ": " + p.stagesPassed + " of " + p.stages + " stages pass"))), (!debug.length && !projects.length) ? h("p", { class: "muted" }, "None yet.") : null)));
    // own applications
    const t = h("input", { id: "app-title", type: "text", required: true }), u = h("input", { id: "app-url", type: "url", placeholder: "https://" }), ds = h("textarea", { id: "app-desc", rows: "2" });
    const form = h("form", { class: "panel" }, h("h2", {}, "My applications"), h("p", { class: "small muted" }, "Add applications you built outside the academy. They are included in your exported README."),
      h("ul", {}, apps.map((a, i) => h("li", {}, h("strong", {}, a.title), a.url ? " · " + a.url : "", a.description ? " · " + a.description : "", " ", h("button", { type: "button", class: "btn-sm", onclick: async () => { apps.splice(i, 1); await progress.record("portfolio:apps", { items: apps }); draw(); } }, "Remove")))),
      h("div", { class: "grid-2" }, h("div", { class: "field" }, h("label", { for: "app-title" }, "Title"), t), h("div", { class: "field" }, h("label", { for: "app-url" }, "Link (optional)"), u)), h("div", { class: "field" }, h("label", { for: "app-desc" }, "Description"), ds), h("button", { type: "submit", class: "btn-sm" }, "Add application"));
    form.addEventListener("submit", async (e) => { e.preventDefault(); if (!t.value.trim()) return; if (u.value && !/^https?:\/\//.test(u.value)) { toast("Links must start with http:// or https://"); return; } apps.push({ title: t.value.trim().slice(0, 120), url: u.value.trim().slice(0, 300), description: ds.value.trim().slice(0, 500) }); await progress.record("portfolio:apps", { items: apps }); announce("Application added."); draw(); });
    host.append(form);
    // export / import
    const nameI = h("input", { id: "pf-name", type: "text", value: name, placeholder: "Your name (optional)" });
    nameI.addEventListener("change", () => progress.record("portfolio:profile", { name: nameI.value.slice(0, 80) }));
    const file = h("input", { id: "pf-import", type: "file", accept: "application/json,.json" });
    let clearArmed = false;
    const clearB = h("button", { type: "button", class: "btn-sm danger" }, "Clear all progress");
    clearB.addEventListener("click", async () => { if (!clearArmed) { clearArmed = true; clearB.textContent = "Press again to clear everything"; setTimeout(() => { clearArmed = false; clearB.textContent = "Clear all progress"; }, 5000); return; } await progress.store.clearAll(); toast("All progress cleared."); draw(); });
    host.append(h("section", { class: "panel" }, h("h2", {}, "Export and back up"),
      h("div", { class: "field" }, h("label", { for: "pf-name" }, "Name for the README"), nameI),
      h("div", { class: "row" },
        h("button", { type: "button", class: "btn-sm", onclick: () => download("README.md", buildReadme({ name: nameI.value, lessons, exercises, debug, projects, skills, apps }), "text/markdown") }, "Download portfolio README"),
        h("button", { type: "button", class: "btn-sm", onclick: async () => download("jspa-progress.json", JSON.stringify(await progress.store.exportData(), null, 1), "application/json") }, "Export progress (JSON)"),
        clearB),
      h("div", { class: "field" }, h("label", { for: "pf-import" }, "Import progress from a JSON export"), file)));
    file.addEventListener("change", async () => { const f = file.files[0]; if (!f) return; if (f.size > 5e6) return toast("That file is too large."); try { const n = await progress.store.importData(JSON.parse(await f.text())); toast("Imported " + n + " entries."); draw(); } catch (e) { toast("Import failed: " + e.message); } });
  }
  await draw();
}
