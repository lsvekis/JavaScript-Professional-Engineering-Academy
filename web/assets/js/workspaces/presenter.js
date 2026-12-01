// Presenter Mode: narration and screen actions beside the live academy page (same-origin frame),
// a check that every named control exists, and CSV export for video production.
import { h, announce, download } from "../core/dom.js";

const csvCell = (v) => '"' + String(v ?? "").replace(/"/g, '""') + '"';
export function toCSV(demos) {
  const rows = [["demo_id", "title", "page", "minutes", "step", "narration", "screen_action", "expected_result", "target"]];
  demos.forEach((d) => d.steps.forEach((s, i) => rows.push([d.id, d.title, d.page, d.minutes, i + 1, s.say, s.do, s.expect, s.target.text || s.target.selector || ""])));
  return rows.map((r) => r.map(csvCell).join(",")).join("\r\n") + "\r\n";
}
export function findTarget(doc, t) {
  if (t.selector) return doc.querySelector(t.selector);
  if (t.text) return [...doc.querySelectorAll("button, a, summary, label, select, [role=tab]")].find((el) => el.textContent.trim() === t.text) || null;
  return null;
}
export function mount(host, data, { base }) {
  const demos = data.demos || [];
  const id = new URLSearchParams(location.search).get("demo");
  const d = demos.find((x) => x.id === id);
  host.innerHTML = "";
  const exportB = h("button", { type: "button", class: "btn-sm", onclick: () => download("jspa-presenter-demos.csv", toCSV(demos), "text/csv") }, "Export all demonstrations (CSV)");
  if (!d) {
    host.append(h("div", { class: "row" }, exportB), h("ol", { class: "demo-list" }, demos.map((x) => h("li", {}, h("a", { href: "?demo=" + x.id }, x.title), h("span", { class: "small muted" }, " · " + x.minutes + " min · " + x.steps.length + " steps · " + x.objective)))));
    return;
  }
  let i = 0;
  const frame = h("iframe", { class: "presenter-frame", title: "Academy page for this demonstration", src: base + d.page });
  const stepEl = h("div", { class: "panel", "aria-live": "polite" });
  const prev = h("button", { type: "button", class: "btn-sm" }, "◀ Previous"), next = h("button", { type: "button", class: "primary" }, "Next step ▶");
  const checkEl = h("p", { class: "small" });
  const highlight = h("button", { type: "button", class: "btn-sm" }, "Highlight the control");
  host.append(h("p", {}, h("a", { href: "./" }, "← All demonstrations"), " ", exportB), h("h2", {}, d.title), h("p", { class: "muted" }, d.objective + " · about " + d.minutes + " minutes"),
    h("div", { class: "presenter" }, h("div", {}, stepEl, h("div", { class: "runbar" }, prev, next, highlight), checkEl, h("h3", {}, "Full script"), h("ol", { class: "small" }, d.steps.map((s) => h("li", {}, h("strong", {}, "Say: "), s.say, h("br"), h("strong", {}, "Do: "), s.do, h("br"), h("strong", {}, "Expect: "), s.expect)))), frame));
  const doc = () => { try { return frame.contentDocument; } catch (e) { return null; } };
  function show() {
    const s = d.steps[i]; stepEl.innerHTML = "";
    stepEl.append(h("p", { class: "small muted" }, "Step " + (i + 1) + " of " + d.steps.length), h("p", { class: "say" }, s.say), h("p", {}, h("strong", {}, "Screen action: "), s.do), h("p", {}, h("strong", {}, "Expected: "), s.expect));
    prev.disabled = i === 0; next.disabled = i === d.steps.length - 1;
    verify();
  }
  function verify() {
    const dc = doc(); if (!dc || dc.documentElement.dataset.hydrated !== "true") { checkEl.textContent = "Waiting for the page to load…"; return; }
    const s = d.steps[i]; const el = findTarget(dc, s.target);
    checkEl.className = "small " + (el ? "ok-text" : "no-text");
    checkEl.textContent = el ? "✓ The control named in this step is on the page." : "✗ Could not find " + (s.target.text ? '"' + s.target.text + '"' : s.target.selector) + " on the page. Scroll or open the section first.";
    return el;
  }
  prev.addEventListener("click", () => { i--; show(); });
  next.addEventListener("click", () => { i++; show(); announce("Step " + (i + 1)); });
  highlight.addEventListener("click", () => { const el = verify(); if (el) { el.scrollIntoView({ block: "center" }); el.style.outline = "4px solid #f0db4f"; setTimeout(() => (el.style.outline = ""), 2500); } });
  frame.addEventListener("load", () => { const dc = doc(); if (!dc) return; if (dc.documentElement.dataset.hydrated === "true") verify(); else dc.addEventListener("jspa-ready", verify); });
  show();
}
