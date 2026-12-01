// Learning object 014: Function argument explorer. Shows which parameter receives each argument, including defaults, missing values and rest parameters.
import { h, announce, exprField, chips, report, FMT } from "./kit.js";

// Split a parameter or argument list on top-level commas.
export function splitTop(s) {
  const out = []; let depth = 0, q = null, cur = "";
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (q) { cur += ch; if (ch === "\\") { cur += s[++i] || ""; continue; } if (ch === q) q = null; continue; }
    if (ch === '"' || ch === "'" || ch === "`") { q = ch; cur += ch; continue; }
    if ("([{".includes(ch)) depth++; if (")]}".includes(ch)) depth--;
    if (ch === "," && depth === 0) { out.push(cur.trim()); cur = ""; continue; }
    cur += ch;
  }
  if (cur.trim()) out.push(cur.trim());
  return out;
}
export const paramName = (p) => p.replace(/^\.\.\./, "").split("=")[0].trim();

export function mount(host, cfg) {
  host.innerHTML = "";
  const presets = cfg.presets || [
    { label: "Exact match", params: "name, country", args: '"Ada", "UK"' },
    { label: "Missing argument", params: "name, country", args: '"Grace"' },
    { label: "Default used", params: 'name, country = "Canada"', args: '"Grace"' },
    { label: "undefined vs null", params: "a = 1, b = 2", args: "undefined, null" },
    { label: "Extra arguments", params: "a, b", args: "1, 2, 3, 4" },
    { label: "Rest parameter", params: "label, ...prices", args: '"Cart", 4, 10, 2.5' },
  ];
  const p = exprField("Parameters: function f( … )", presets[0].params, go), a = exprField("Arguments: f( … )", presets[0].args, go);
  const out = h("div", { class: "table-wrap", "aria-live": "polite" }), err = h("div");
  host.append(h("div", { class: "fields-grid" }, p.el, a.el), h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Call the function")),
    chips("Examples", presets, (x) => { p.input.value = x.params; a.input.value = x.args; go(); }), out, err);
  async function go() {
    const params = splitTop(p.input.value), args = splitTop(a.input.value);
    const names = params.map(paramName).filter((n) => /^[A-Za-z_$][\w$]*$/.test(n));
    const code = FMT + "function f(" + p.input.value + ") {\n  return { values: [" + names.map((n) => "__f(" + n + ")").join(", ") + "], count: arguments.length };\n}\nconst __r = f(" + a.input.value + ");\nconsole.log(JSON.stringify(__r));\n";
    out.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    const tb = h("tbody");
    params.forEach((par, i) => {
      const rest = par.startsWith("..."), def = par.includes("="), given = rest ? args.slice(i).join(", ") : args[i];
      const how = rest ? "collected the remaining arguments into an array" : given === undefined ? (def ? "no argument, so the default was used" : "no argument, so it is undefined") : given.trim() === "undefined" && def ? "undefined was passed, so the default was used" : "received argument " + (i + 1);
      tb.append(h("tr", {}, h("th", { scope: "row", class: "mono" }, par), h("td", { class: "mono" }, r.values[i]), h("td", { class: "small" }, how)));
    });
    if (args.length > params.length && !params.some((x) => x.startsWith("..."))) tb.append(h("tr", {}, h("th", { scope: "row" }, "Ignored"), h("td", { class: "mono" }, args.slice(params.length).join(", ")), h("td", { class: "small" }, "extra arguments have no parameter")));
    out.append(h("table", { class: "kv-table" }, h("thead", {}, h("tr", {}, h("th", {}, "Parameter"), h("th", {}, "Value inside f"), h("th", {}, "Why"))), tb), h("p", { class: "small muted" }, "arguments.length is " + r.count + "."));
    announce(params.length + " parameters, " + r.count + " arguments");
  }
  return go();
}
