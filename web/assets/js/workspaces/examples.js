// Examples library: filter cards by search text, environment, level and difficulty.
import { h } from "../core/dom.js";

export function mount(host, data) {
  const ex = data.examples || {}; const cards = [...host.querySelectorAll(".card")];
  const ids = data.exampleList || Object.keys(ex);
  cards.forEach((c, i) => { c.dataset.id = ids[i]; });
  const uniq = (k) => [...new Set(ids.map((id) => ex[id] && ex[id][k]).filter(Boolean))];
  const q = h("input", { id: "ex-q", type: "search", placeholder: "for example console.table, error, template" });
  const env = h("select", { id: "ex-env" }, h("option", { value: "" }, "Any"), h("option", { value: "worker" }, "Console"), h("option", { value: "dom" }, "Browser page"));
  const diff = h("select", { id: "ex-diff" }, h("option", { value: "" }, "Any"), uniq("difficulty").map((d) => h("option", { value: d }, d)));
  const count = h("p", { class: "small muted", "aria-live": "polite" });
  host.prepend(h("div", { class: "row toolbar" }, h("div", { class: "field" }, h("label", { for: "ex-q" }, "Search"), q), h("div", { class: "field" }, h("label", { for: "ex-env" }, "Runs in"), env), h("div", { class: "field" }, h("label", { for: "ex-diff" }, "Difficulty"), diff)), count);
  const apply = () => {
    const t = q.value.trim().toLowerCase(); let n = 0;
    cards.forEach((c) => { const e = ex[c.dataset.id] || {}; const hay = [e.id, e.title, e.explanation, (e.concepts || []).join(" "), e.feature, e.browserApi, e.code].join(" ").toLowerCase();
      const show = (!t || hay.includes(t)) && (!env.value || e.env === env.value) && (!diff.value || e.difficulty === diff.value); c.hidden = !show; if (show) n++; });
    count.textContent = n + " of " + cards.length + " examples";
  };
  [q, env, diff].forEach((x) => x.addEventListener("input", apply)); apply();
}
