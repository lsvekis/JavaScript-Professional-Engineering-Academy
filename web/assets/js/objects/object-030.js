// Learning object 030: Optional chaining and fallback laboratory. Compares a plain chain with an optional chain, and || with ?? and default parameters.
import { h, announce, exprField, chips, table, grid, report, FMT } from "./kit.js";

const toOptional = (chain) => chain.replace(/\s+/g, "").replace(/\?\./g, ".").replace(/\.(?=[A-Za-z_$])/g, "?.").replace(/\[/g, "?.[").replace(/\(\)/g, "?.()").replace(/^data\?\./, "data?.");

export function mount(host, cfg) {
  host.innerHTML = "";
  const obj = exprField("data =", cfg.start || "{ user: { name: \"Ada\", address: null }, tags: [] }", go);
  const chain = exprField("Chain (start with data)", cfg.chain || "data.user.address.city", go);
  const fb = exprField("Fallback", cfg.fallback || "\"Unknown\"", go);
  const out1 = h("div", { "aria-live": "polite" }), v1 = h("p", { class: "feedback" }), err1 = h("div");
  const val = exprField("Value to test", cfg.value || "0", run2);
  const out2 = h("div", { "aria-live": "polite" }), v2 = h("p", { class: "feedback" }), err2 = h("div");
  host.append(h("h3", {}, "Optional chaining"), obj.el, chain.el, fb.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Compare chains")),
    chips("Chains", cfg.chains || ["data.user.name", "data.user.address.city", "data.profile.photo.url", "data.tags[0]", "data.user.greet()"], (p) => { chain.input.value = p; go(); }), v1, out1, err1,
    h("h3", {}, "|| versus ?? versus a default parameter"), val.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: run2 }, "Compare fallbacks")),
    chips("Values", ["0", "\"\"", "false", "null", "undefined", "NaN", "\"Ada\""], (p) => { val.input.value = p; run2(); }), v2, out2, err2);
  async function go() {
    const plain = chain.input.value.trim().replace(/\?\./g, "."), opt = toOptional(plain);
    const code = FMT + "const data = (\n" + obj.input.value + "\n);\nconst __fb = (\n" + fb.input.value + "\n);\nlet __p, __pe = null;\ntry { __p = __f(" + plain + "); } catch (e) { __pe = e.name + \": \" + e.message; }\n" +
      "const __o = " + opt + ";\nconsole.log(JSON.stringify({ p: __p, pe: __pe, o: __f(__o), n: __f(__o ?? __fb), or: __f(__o || __fb) }));\n";
    out1.innerHTML = "";
    const r = await report(code, err1); if (!r) return;
    out1.append(table([[plain, r.pe || r.p, r.pe ? "no-text" : "ok-text"], [opt, r.o, "ok-text"], [opt + " ?? " + fb.input.value, r.n], [opt + " || " + fb.input.value, r.or]]));
    v1.className = "feedback " + (r.pe ? "no" : "ok");
    v1.textContent = r.pe ? "The plain chain throws because a value along the way is null or undefined. ?. stops there and gives undefined, and ?? supplies the fallback." : r.o === "undefined" ? "Nothing threw: the last property is simply missing, so both chains give undefined." : "Every step exists, so the plain and optional chains give the same value.";
    announce(v1.textContent);
  }
  async function run2() {
    const code = FMT + "const v = (\n" + val.input.value + "\n);\nconst __d = (x = \"fallback\") => x;\nconsole.log(JSON.stringify({ v: __f(v), or: __f(v || \"fallback\"), nc: __f(v ?? \"fallback\"), dp: __f(__d(v)), falsy: !v, nullish: v === null || v === undefined }));\n";
    out2.innerHTML = "";
    const r = await report(code, err2); if (!r) return;
    out2.append(grid(["Expression", "Result"], [["v", r.v], ["v || \"fallback\"", [r.or, r.or === "\"fallback\"" ? "no-text" : "ok-text"]], ["v ?? \"fallback\"", [r.nc, r.nc === "\"fallback\"" ? "no-text" : "ok-text"]], ["((x = \"fallback\") => x)(v)", [r.dp, r.dp === "\"fallback\"" ? "no-text" : "ok-text"]]]));
    v2.className = "feedback " + (r.falsy && !r.nullish ? "no" : "ok");
    v2.textContent = r.nullish ? r.v + " is nullish, so both || and ?? fall back" + (r.v === "undefined" ? ", and so does a default parameter." : "; a default parameter does not, because it only replaces undefined.") : r.falsy ? r.v + " is falsy but not nullish: || replaces it, ?? keeps it. Use ?? when " + r.v + " is a valid value." : r.v + " is truthy, so every form keeps it.";
    announce(v2.textContent);
  }
  run2();
  return go();
}
