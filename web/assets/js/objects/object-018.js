// Learning object 018: Array sorting laboratory. Compares default sort with a comparator and shows that sort changes the original array.
import { h, announce, exprField, chips, table, report, FMT } from "./kit.js";

const CMPS = ["", "(a, b) => a - b", "(a, b) => b - a", "(a, b) => a.localeCompare(b)", "(a, b) => a.price - b.price", "(a, b) => a.name.localeCompare(b.name)"];

export function mount(host, cfg) {
  host.innerHTML = "";
  const arr = exprField("Array", cfg.start || "[10, 1, 25, 3, 100]", go);
  const cmp = exprField("Compare function (leave empty for the default sort)", cfg.compare || "(a, b) => a - b", go);
  const out = h("div", { "aria-live": "polite" }), err = h("div"), verdict = h("p", { class: "feedback" });
  host.append(arr.el, cmp.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Sort")),
    chips("Arrays", cfg.presets || ["[10, 1, 25, 3, 100]", "[\"pear\", \"Apple\", \"fig\"]", "[{ name: \"Mug\", price: 8 }, { name: \"Lamp\", price: 30 }, { name: \"Pen\", price: 2 }]"], (p) => { arr.input.value = p; go(); }),
    chips("Compare functions", CMPS.map((c) => c || "(default)"), (p) => { cmp.input.value = p === "(default)" ? "" : p; go(); }), verdict, out, err);
  async function go() {
    const c = cmp.input.value.trim();
    const code = FMT + "const __a = (\n" + arr.input.value + "\n);\nif (!Array.isArray(__a)) throw new TypeError(\"Enter an array literal\");\n" +
      "const __orig = __f(__a);\nconst __def = __f([...__a].sort());\n" + (c ? "const __cmp = (\n" + c + "\n);\nconst __res = __f([...__a].sort(__cmp));\n" : "const __res = __def;\n") +
      "const __m = [...__a]; const __ret = __m.sort(" + (c ? "__cmp" : "") + ");\n" +
      "console.log(JSON.stringify({ orig: __orig, def: __def, res: __res, same: __ret === __m, mutated: __f(__m) !== __orig }));\n";
    out.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    out.append(table([["Original", r.orig], ["Default .sort()", r.def, r.def !== r.res ? "no-text" : ""], [c ? ".sort(" + c + ")" : "Result", r.res, "ok-text"], ["Does sort change the array?", r.mutated ? "yes: it sorts in place and returns the same array" : "this array was already in order"]]));
    verdict.className = "feedback " + (r.def === r.res ? "ok" : "no");
    verdict.textContent = r.def === r.res ? "The default sort and your comparison agree for this array." : "The default sort converts items to strings and compares them as text, so it disagrees with your compare function. Use a compare function for numbers and objects; copy first ([...arr] or toSorted) to keep the original.";
    announce(verdict.textContent);
  }
  return go();
}
