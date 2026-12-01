// Learning object 031: Set operations explorer. Builds two Sets from arrays and shows union, intersection, differences and subset checks.
import { h, announce, exprField, chips, grid, report, FMT } from "./kit.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const a = exprField("Array A", cfg.a || "[\"js\", \"css\", \"html\", \"js\"]", go);
  const b = exprField("Array B", cfg.b || "[\"js\", \"node\", \"css\"]", go);
  const out = h("div", { "aria-live": "polite" }), err = h("div"), verdict = h("p", { class: "feedback ok" });
  host.append(h("div", { class: "fields-grid" }, a.el, b.el), h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Compare sets")),
    chips("Examples", cfg.presets || [["[\"js\", \"css\", \"html\", \"js\"]", "[\"js\", \"node\", \"css\"]"], ["[1, 2, 2, 3]", "[1, 2]"], ["[\"ada\", \"grace\"]", "[\"linus\"]"], ["[1, \"1\", NaN, NaN]", "[1]"]], (p) => { a.input.value = p[0]; b.input.value = p[1]; go(); }), verdict, out, err);
  async function go() {
    const code = FMT + "const A = new Set(\n" + a.input.value + "\n);\nconst B = new Set(\n" + b.input.value + "\n);\n" +
      "const rows = [[\"new Set(A)\", __f(A), \"duplicates removed\"], [\"new Set(B)\", __f(B), \"\"], [\"union\", __f(new Set([...A, ...B])), \"[...new Set([...A, ...B])]\"], [\"intersection\", __f(new Set([...A].filter((x) => B.has(x)))), \"[...A].filter((x) => B.has(x))\"], [\"A minus B\", __f(new Set([...A].filter((x) => !B.has(x)))), \"[...A].filter((x) => !B.has(x))\"], [\"B minus A\", __f(new Set([...B].filter((x) => !A.has(x)))), \"[...B].filter((x) => !A.has(x))\"], [\"symmetric difference\", __f(new Set([...A, ...B].filter((x) => !(A.has(x) && B.has(x))))), \"in exactly one set\"], [\"B is a subset of A\", __f([...B].every((x) => A.has(x))), \"[...B].every((x) => A.has(x))\"]];\n" +
      "console.log(JSON.stringify({ rows, dup: " + "(" + a.input.value + ").length - A.size }));\n";
    out.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    out.append(grid(["Operation", "Result", "How"], r.rows));
    verdict.textContent = r.dup > 0 ? "A had " + r.dup + " duplicate value" + (r.dup === 1 ? "" : "s") + "; the Set keeps one copy of each. Sets compare like === except that NaN matches NaN." : "Every value in A was already unique. Membership checks with has() are fast even for large sets.";
    announce(verdict.textContent);
  }
  return go();
}
