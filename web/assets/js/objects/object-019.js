// Learning object 019: Array search explorer. Runs every search method on the same array and target so their results can be compared.
import { h, announce, exprField, chips, grid, report, FMT } from "./kit.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const arr = exprField("Array", cfg.start || "[4, 18, 7, 22, 18]", go);
  const val = exprField("Value to look for", cfg.value || "18", go);
  const pred = exprField("Test function", cfg.test || "(x) => x > 10", go);
  const out = h("div", { "aria-live": "polite" }), err = h("div"), verdict = h("p", { class: "feedback" });
  host.append(h("div", { class: "fields-grid" }, arr.el, val.el), pred.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Search")),
    chips("Examples", cfg.presets || [["[4, 18, 7, 22, 18]", "18", "(x) => x > 10"], ["[\"ada\", \"grace\", \"linus\"]", "\"Grace\"", "(n) => n.startsWith(\"g\")"], ["[{ id: 1, name: \"Mug\" }, { id: 2, name: \"Lamp\" }]", "2", "(p) => p.id === 2"]], (p) => { arr.input.value = p[0]; val.input.value = p[1]; pred.input.value = p[2]; go(); }), verdict, out, err);
  async function go() {
    const code = FMT + "const __a = (\n" + arr.input.value + "\n);\nif (!Array.isArray(__a)) throw new TypeError(\"Enter an array literal\");\nconst __v = (\n" + val.input.value + "\n);\nconst __p = (\n" + pred.input.value + "\n);\n" +
      "console.log(JSON.stringify({ rows: [[\"indexOf(value)\", __f(__a.indexOf(__v))], [\"lastIndexOf(value)\", __f(__a.lastIndexOf(__v))], [\"includes(value)\", __f(__a.includes(__v))], [\"find(test)\", __f(__a.find(__p))], [\"findIndex(test)\", __f(__a.findIndex(__p))], [\"findLast(test)\", __f(__a.findLast ? __a.findLast(__p) : undefined)], [\"some(test)\", __f(__a.some(__p))], [\"every(test)\", __f(__a.every(__p))], [\"filter(test)\", __f(__a.filter(__p))]], objs: __a.some((x) => x && typeof x === \"object\"), hit: __a.includes(__v) }));\n";
    out.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    const RET = { "indexOf(value)": "first index, or -1", "lastIndexOf(value)": "last index, or -1", "includes(value)": "true or false", "find(test)": "first matching item, or undefined", "findIndex(test)": "first matching index, or -1", "findLast(test)": "last matching item, or undefined", "some(test)": "true if any item passes", "every(test)": "true if all items pass", "filter(test)": "all matching items, as a new array" };
    out.append(grid(["Method", "Result", "Returns"], r.rows.map(([m, v]) => [m, [v, v === "-1" || v === "undefined" || v === "false" ? "no-text" : "ok-text"], RET[m]])));
    verdict.className = "feedback " + (r.hit ? "ok" : "no");
    verdict.textContent = r.hit ? "The value is in the array. indexOf and includes compare with ===." : r.objs ? "indexOf and includes compare with ===, so they cannot find objects by their contents. Use find or findIndex with a test function." : "The value is not in the array (=== comparison, case-sensitive for strings).";
    announce(verdict.textContent);
  }
  return go();
}
