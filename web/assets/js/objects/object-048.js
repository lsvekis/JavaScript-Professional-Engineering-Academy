// Learning object 048: JSON serialization laboratory. Serializes a value with JSON.stringify, parses it back and
// compares what went in with what came out. The value runs in the sandbox like every other expression object.
import { h, announce, exprField, chips, table, report, FMT } from "./kit.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const val = exprField("Value", cfg.start || "{ name: \"Ada\", joined: new Date(Date.UTC(2027, 0, 2)), tags: new Set([\"js\"]), score: NaN, note: undefined }", go);
  const out = h("div", { "aria-live": "polite" }), fb = h("p", { class: "feedback" }), err = h("div");
  host.append(val.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Stringify and parse")),
    chips("Values", cfg.values || ["[1, \"two\", true, null]", "{ when: new Date(0) }", "{ a: undefined, f() {} }", "[undefined, NaN, Infinity]", "new Map([[\"k\", 1]])", "\"text\"", "undefined", "{ big: 10n }"], (p) => { val.input.value = p; go(); }), fb, out, err);
  async function go() {
    const code = FMT + "const v = (\n" + val.input.value + "\n);\nlet t, e = null, back;\ntry { t = JSON.stringify(v); } catch (x) { e = x.name + \": \" + x.message; }\nif (t !== undefined && e === null) back = JSON.parse(t);\n" +
      "console.log(JSON.stringify({ input: __f(v), json: e ? null : t === undefined ? \"undefined (nothing to store)\" : t, back: __f(back), error: e, same: e === null && t !== undefined && __f(back) === __f(v) }));\n";
    out.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    out.append(table([["Value in memory", r.input], ["JSON.stringify(value)", r.error || r.json, r.error ? "no-text" : ""], ["JSON.parse(json)", r.error ? "(not run)" : r.back, r.same ? "ok-text" : "no-text"]]));
    fb.className = "feedback " + (r.same ? "ok" : "no");
    fb.textContent = r.error ? "JSON.stringify threw " + r.error + ". BigInt values (and objects that refer to themselves) cannot be serialized." : r.same ? "The value survived the round trip unchanged." : "The value changed on the way through JSON: compare the first and last rows. Dates become strings, Map and Set become {}, undefined and functions disappear from objects, and NaN and Infinity become null.";
    announce(fb.textContent);
  }
  return go();
}
