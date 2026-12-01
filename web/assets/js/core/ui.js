// Page shell behaviour: theme, learning mode, "What should I do next?" and section progress.
import { h, $, $$, announce } from "./dom.js";
import * as progress from "./progress.js";
import { BASE } from "../execution/client.js";

const lsGet = (k, d) => { try { return localStorage.getItem(k) || d; } catch (e) { return d; } };
const lsSet = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} };

export function initTheme() {
  const btn = $("#theme-toggle"); if (!btn) return;
  const apply = (t) => { if (t === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", t); btn.textContent = t === "dark" ? "☾ Dark" : t === "light" ? "☀ Light" : "◐ Auto"; btn.setAttribute("aria-label", "Theme: " + t + ". Change theme"); };
  let t = lsGet("jspa-theme", "auto"); apply(t);
  btn.addEventListener("click", () => { t = t === "auto" ? "light" : t === "light" ? "dark" : "auto"; lsSet("jspa-theme", t); apply(t); announce("Theme " + t); });
}

export function initMode() {
  const mode = lsGet("jspa-mode", "guided");
  document.body.dataset.mode = mode;
  $$("[data-set-mode]").forEach((b) => {
    b.setAttribute("aria-pressed", String(b.dataset.setMode === mode));
    b.addEventListener("click", () => {
      const m = b.dataset.setMode; document.body.dataset.mode = m; lsSet("jspa-mode", m); progress.setPrefs({ mode: m });
      $$("[data-set-mode]").forEach((x) => x.setAttribute("aria-pressed", String(x.dataset.setMode === m)));
      announce({ guided: "Guided Learning", explore: "Independent Exploration", professional: "Professional Engineering" }[m] + " mode. Your progress is kept.");
      document.dispatchEvent(new CustomEvent("jspa-mode", { detail: m }));
    });
  });
}

let curriculum = null;
export async function loadCurriculum() {
  if (curriculum) return curriculum;
  const r = await fetch(BASE + "assets/data/curriculum.json"); curriculum = await r.json(); return curriculum;
}

export async function recommendNext() {
  const c = await loadCurriculum(); const d = await progress.store.all();
  for (const L of c.lessons.filter((x) => x.available)) {
    const s = progress.computeLessonState(L, d);
    if (s.state === "not-started") return { title: "Start Lesson " + L.number + ": " + L.title, why: "It is the next lesson you have not opened yet.", href: BASE + L.url };
    if (s.passed < s.total) { const exId = L.exercises.find((id) => !(d["exercise:" + id] || {}).passed); return { title: "Finish the exercises in Lesson " + L.number, why: s.passed + " of " + s.total + " guided exercises pass so far.", href: BASE + L.url + "#" + exId }; }
    if (s.quizTotal && s.quizCorrect / s.quizTotal < 0.7) return { title: "Take the knowledge check in Lesson " + L.number, why: "Demonstrating a lesson needs 70% on its knowledge check.", href: BASE + L.url + "#knowledge-check" };
    if (!s.debugSolved) return { title: "Solve the debugging investigation in Lesson " + L.number, why: "Mastery needs a solved investigation as well as passed exercises.", href: BASE + L.url + "#debugging" };
  }
  for (const P of c.projects.filter((x) => x.available)) {
    const p = d["project:" + P.id] || {};
    if (!p.passed) return { title: "Build Project " + P.number + ": " + P.title, why: "You have demonstrated the available lessons; a project shows you can combine them.", href: BASE + P.url };
  }
  const ma = (c.assessments || []).find((a) => a.available && !(d["assessment:" + a.id] || {}).passed);
  if (ma) return { title: "Take the " + ma.title, why: "It confirms mastery of the module.", href: BASE + ma.url };
  return { title: "Open the JavaScript Playground", why: "You have completed every available activity. More lessons are being added; experiment freely meanwhile.", href: BASE + "playground/" };
}

export function initNext() {
  const btn = $("#next-btn"); if (!btn) return;
  const dlg = h("dialog", { "aria-labelledby": "next-title" });
  dlg.innerHTML = '<div class="dlg-head"><h2 id="next-title">What should I do next?</h2><button type="button" class="btn-sm" data-close>Close</button></div><div class="dlg-body"><p class="muted">Checking your progress…</p></div>';
  document.body.append(dlg);
  dlg.querySelector("[data-close]").addEventListener("click", () => dlg.close());
  btn.addEventListener("click", async () => {
    dlg.showModal();
    const body = dlg.querySelector(".dlg-body");
    const n = await recommendNext();
    body.innerHTML = "";
    body.append(h("p", {}, h("strong", {}, n.title)), h("p", { class: "muted" }, n.why), h("p", {}, h("a", { class: "btn btn-primary", href: n.href }, "Go there →")),
      h("p", { class: "small muted" }, "Recommendations come from your passed exercises, answers and solved investigations stored in this browser. ", h("a", { href: BASE + "portfolio/" }, "See your progress")));
    body.querySelector("a").focus();
  });
}

export function initShell() { initTheme(); initMode(); initNext(); }
