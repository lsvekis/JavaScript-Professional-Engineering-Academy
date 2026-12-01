// Renders assessment results. Results are announced to screen readers.
// Client-side tests help you learn; they are not secret and cannot prevent tampering.
import { h, announce } from "../core/dom.js";
export function renderTests(host, results, { title = "Tests" } = {}) {
  host.innerHTML = "";
  if (!results || !results.length) return { passed: 0, total: 0, all: false };
  const passed = results.filter((r) => r.pass).length, total = results.length;
  const all = passed === total;
  const box = h("div", { class: "tests" });
  box.append(h("div", { class: "tests-head" }, h("span", {}, title + ": " + passed + " of " + total + " passed"), h("span", { class: "badge " + (all ? "ok" : "warn") }, all ? "All tests pass" : "Keep going")));
  const ul = h("ul");
  results.forEach((r) => {
    const li = h("li", { class: r.pass ? "pass" : "fail" },
      h("span", { class: "ic", "aria-hidden": "true" }, r.pass ? "✓" : "✗"),
      h("span", {}, h("span", { class: "sr" }, r.pass ? "Passed: " : "Failed: "), r.name, r.hidden ? h("span", { class: "badge", title: "An extra evaluation case that checks your solution with different values. It is not secret: you can read it in the downloadable tests." }, " extra case") : null));
    const det = h("div", { class: "detail" });
    if (r.expected) det.append(h("div", {}, "Expected: ", h("code", {}, r.expected)));
    det.append(h("div", {}, "Actual: ", h("code", {}, r.actual || "")));
    if (!r.pass && r.explain) det.append(h("div", {}, r.explain));
    if (r.ms != null && r.ms > 0.5) det.append(h("div", { class: "tiny" }, r.ms + " ms"));
    li.append(det); ul.append(li);
  });
  box.append(ul); host.append(box);
  announce(title + ": " + passed + " of " + total + " passed.");
  return { passed, total, all };
}
