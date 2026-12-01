// Roadmap: adds the learner's state to each available lesson and a progress summary per level.
import { h } from "../core/dom.js";
import { loadCurriculum, recommendNext } from "../core/ui.js";
import * as progress from "../core/progress.js";

export async function mount(host, data, { base }) {
  const c = await loadCurriculum(); const d = await progress.store.all();
  const states = Object.fromEntries(c.lessons.filter((l) => l.available).map((l) => [l.id, progress.computeLessonState(l, d).state]));
  host.querySelectorAll("li").forEach((li) => {
    const a = li.querySelector("a"); if (!a) return;
    const L = c.lessons.find((l) => a.getAttribute("href").endsWith(l.url)); if (!L || !states[L.id]) return;
    li.prepend(h("i", { class: "state-dot", "data-s": states[L.id], title: progress.STATE_LABEL[states[L.id]] }));
    a.setAttribute("aria-description", progress.STATE_LABEL[states[L.id]]);
  });
  const n = await recommendNext();
  const done = Object.values(states).filter((s) => s === "demonstrated" || s === "mastered").length;
  host.prepend(h("div", { class: "note" }, h("p", {}, h("strong", {}, "Your progress: "), done + " of " + Object.keys(states).length + " available lessons demonstrated or mastered (150 planned). "), h("p", {}, h("strong", {}, "Recommended next: "), h("a", { href: n.href }, n.title), h("span", { class: "small muted" }, " · " + n.why))));
}
