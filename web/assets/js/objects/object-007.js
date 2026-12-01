// Learning object 007: Equality comparison laboratory. Compares two values with ===, ==, Object.is and friends in the sandbox.
import { h, announce, exprField, chips, table, report, FMT } from "./kit.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const pairs = cfg.pairs || [['"5"', "5"], ["0", '""'], ["null", "undefined"], ["NaN", "NaN"], ["[1]", "[1]"], ['"apple"', '"Apple"'], ['"10"', '"9"'], ["0", "-0"]];
  const a = exprField("Left value", pairs[0][0], go), b = exprField("Right value", pairs[0][1], go);
  const out = h("div", { class: "table-wrap", "aria-live": "polite" }), err = h("div"), verdict = h("p", { class: "feedback" });
  host.append(h("div", { class: "fields-grid" }, a.el, b.el), h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Compare")),
    chips("Example pairs", pairs, (p) => { a.input.value = p[0]; b.input.value = p[1]; go(); }), verdict, out, err);
  async function go() {
    const code = FMT + "const __a = (\n" + a.input.value + "\n);\nconst __b = (\n" + b.input.value + "\n);\n" +
      "console.log(JSON.stringify({ a: __f(__a), b: __f(__b), ta: typeof __a, tb: typeof __b, strict: __a === __b, loose: __a == __b, is: Object.is(__a, __b), ne: __a !== __b, lt: __a < __b, gt: __a > __b }));\n";
    out.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    const yes = (x) => [String(x), x ? "ok-text" : "no-text"];
    out.append(table([["Left", r.a + "   (" + r.ta + ")"], ["Right", r.b + "   (" + r.tb + ")"], ["a === b", ...yes(r.strict)], ["a == b", ...yes(r.loose)], ["Object.is(a, b)", ...yes(r.is)], ["a !== b", ...yes(r.ne)], ["a < b", ...yes(r.lt)], ["a > b", ...yes(r.gt)]]));
    verdict.className = "feedback " + (r.strict === r.loose ? "ok" : "no");
    verdict.textContent = r.strict === r.loose ? "=== and == agree for these values." : "=== and == disagree: == converted " + (r.ta === r.tb ? "the values" : "a " + r.ta + " and a " + r.tb) + " before comparing. Use === to avoid this surprise.";
    announce(verdict.textContent);
  }
  return go();
}
