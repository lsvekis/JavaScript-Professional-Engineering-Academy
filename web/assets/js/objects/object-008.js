// Learning object 008: Logical operator explorer. Shows which operand &&, || and ?? return, and whether the right side ran.
import { h, announce, exprField, chips, table, report, FMT } from "./kit.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const pairs = cfg.pairs || [["true", "false"], ['""', '"Guest"'], ["0", "10"], ["null", '"default"'], ['"Ada"', '"Guest"'], ["undefined", "0"]];
  const a = exprField("Left value (a)", pairs[0][0], go), b = exprField("Right value (b)", pairs[0][1], go);
  const out = h("div", { class: "table-wrap", "aria-live": "polite" }), err = h("div");
  host.append(h("div", { class: "fields-grid" }, a.el, b.el), h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Evaluate")),
    chips("Example pairs", pairs, (p) => { a.input.value = p[0]; b.input.value = p[1]; go(); }), out, err);
  async function go() {
    const code = FMT + "const __a = (\n" + a.input.value + "\n);\nlet __ran = { and: false, or: false, nn: false };\nconst __b = () => (\n" + b.input.value + "\n);\n" +
      "const __and = __a && (__ran.and = true, __b());\nconst __or = __a || (__ran.or = true, __b());\nconst __nn = __a ?? (__ran.nn = true, __b());\n" +
      "console.log(JSON.stringify({ a: __f(__a), b: __f(__b()), ta: !!__a, and: __f(__and), or: __f(__or), nn: __f(__nn), not: !__a, ran: __ran }));\n";
    out.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    const side = (k) => r.ran[k] ? "right side evaluated" : "short-circuit: right side skipped";
    out.append(table([["a", r.a + "   (" + (r.ta ? "truthy" : "falsy") + ")"], ["b", r.b], ["a && b", r.and + "   · " + side("and")], ["a || b", r.or + "   · " + side("or")], ["a ?? b", r.nn + "   · " + side("nn")], ["!a", String(r.not)]]));
    announce("a || b gives " + r.or);
  }
  return go();
}
