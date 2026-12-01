// Learning object 024: Object property inspector. Lists every own property with its value and type, and shows Object.keys, values, entries and key lookups.
import { h, announce, exprField, chips, table, grid, report, FMT } from "./kit.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const obj = exprField("Object", cfg.start || "{ name: \"Ada\", plan: \"pro\", seats: 3, active: true, tags: [\"beta\"] }", go);
  const key = exprField("Look up a key (string)", cfg.key || "\"plan\"", go);
  const out = h("div", { "aria-live": "polite" }), more = h("div"), err = h("div"), verdict = h("p", { class: "feedback" });
  host.append(obj.el, key.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Inspect")),
    chips("Objects", cfg.presets || ["{ name: \"Ada\", plan: \"pro\", seats: 3, active: true, tags: [\"beta\"] }", "{ id: 7, total: 42, customer: { name: \"Grace\" } }", "{ 2: \"b\", 1: \"a\", z: \"last\" }", "{ greet() { return \"hi\"; }, label: \"bot\" }"], (p) => { obj.input.value = p; go(); }),
    chips("Keys", ["\"plan\"", "\"email\"", "\"toString\"", "\"1\""], (p) => { key.input.value = p; go(); }), h("h3", {}, "Properties"), out, verdict, more, err);
  async function go() {
    const code = FMT + "const __o = (\n" + obj.input.value + "\n);\nif (!__o || typeof __o !== \"object\" || Array.isArray(__o)) throw new TypeError(\"Enter an object literal, for example { a: 1 }\");\nconst __k = (\n" + key.input.value + "\n);\n" +
      "console.log(JSON.stringify({ rows: Object.keys(__o).map((k) => [k, __f(__o[k]), Array.isArray(__o[k]) ? \"array\" : __o[k] === null ? \"null\" : typeof __o[k]]), keys: __f(Object.keys(__o)), values: __f(Object.values(__o)), entries: __f(Object.entries(__o)), json: JSON.stringify(__o), k: __f(__k), dot: __f(__o[__k]), inn: __k in __o, own: Object.hasOwn(__o, __k) }));\n";
    out.innerHTML = ""; more.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    out.append(r.rows.length ? grid(["Key", "Value", "Type"], r.rows) : h("p", { class: "muted" }, "This object has no own properties."));
    more.append(table([["Object.keys(obj)", r.keys], ["Object.values(obj)", r.values], ["Object.entries(obj)", r.entries], ["JSON.stringify(obj)", r.json === undefined ? "undefined" : r.json], ["obj[" + r.k + "]", r.dot, r.dot === "undefined" ? "no-text" : "ok-text"], [r.k + " in obj", String(r.inn)], ["Object.hasOwn(obj, " + r.k + ")", String(r.own)]]));
    verdict.className = "feedback " + (r.own ? "ok" : "no");
    verdict.textContent = r.own ? "The key " + r.k + " is an own property, so obj[key] reads its value." : r.inn ? "The key " + r.k + " is inherited (from Object.prototype), so `in` is true but it is not an own property. Use Object.hasOwn for data checks." : "There is no " + r.k + " property, so reading it gives undefined (not an error).";
    announce(verdict.textContent);
  }
  return go();
}
