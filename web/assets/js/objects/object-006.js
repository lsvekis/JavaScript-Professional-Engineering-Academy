// Learning object 006: Type conversion explorer. Shows explicit and implicit conversions of one value, computed in the sandbox.
import { h, announce, exprField, chips, table, report, FMT } from "./kit.js";

const ROWS = [
  ["Number(v)", "Number(__v)"], ["parseInt(v, 10)", "parseInt(__v, 10)"], ["parseFloat(v)", "parseFloat(__v)"], ["+v", "+__v"],
  ["String(v)", "String(__v)"], ["v + \"\"", "__v + \"\""], ["Boolean(v)", "Boolean(__v)"], ["!!v", "!!__v"],
  ["v + 1", "__v + 1"], ["v * 1", "__v * 1"], ["v == 0", "__v == 0"],
];
export function mount(host, cfg) {
  host.innerHTML = "";
  const f = exprField("Value to convert (any expression)", (cfg.presets || ['"42px"'])[0], go);
  const out = h("div", { class: "table-wrap", "aria-live": "polite" }), err = h("div");
  host.append(f.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Convert")),
    chips("Example values", cfg.presets || ['"42px"', '"3.75"', '""', '" 12 "', '"0"', "0", "null", "undefined", "true", "[]", "[5]", "NaN"], (p) => { f.input.value = p; go(); }), out, err);
  async function go() {
    const code = FMT + "const __v = (\n" + f.input.value + "\n);\nconst __rows = [];\n" +
      ROWS.map(([, e]) => "try { const x = " + e + "; __rows.push([__f(x), typeof x]); } catch (e) { __rows.push([e.name, \"error\"]); }").join("\n") +
      "\nconsole.log(JSON.stringify({ v: __f(__v), t: typeof __v, rows: __rows }));\n";
    out.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    out.append(table([["Value", r.v + "   (" + r.t + ")"], ...ROWS.map(([label], i) => [label, r.rows[i][0] + "   (" + r.rows[i][1] + ")", r.rows[i][0] === "NaN" ? "no-text" : ""])]));
    announce("Number gives " + r.rows[0][0]);
  }
  return go();
}
