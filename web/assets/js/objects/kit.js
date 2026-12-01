// Shared helpers for the expression-based learning objects. Everything a learner types runs in the sandbox via runJS.
import { h, announce } from "../core/dom.js";
import { runJS } from "../execution/client.js";
import { renderError } from "../components/runpanel.js";

// Source of a formatter injected into sandboxed programs: shows values the way the academy console does, with quotes on strings.
export const FMT = 'const __f = (v) => typeof v === "string" ? JSON.stringify(v) : typeof v === "function" ? "[Function " + (v.name || "anonymous") + "]" : typeof v === "bigint" ? v + "n" : typeof v === "symbol" ? v.toString() : v instanceof Map ? "Map(" + v.size + ") {" + [...v].map(([k, x]) => __f(k) + " => " + __f(x)).join(", ") + "}" : v instanceof Set ? "Set(" + v.size + ") {" + [...v].map(__f).join(", ") + "}" : Array.isArray(v) ? "[" + v.map(__f).join(", ") + "]" : v && typeof v === "object" ? "{" + Object.keys(v).map((k) => k + ": " + __f(v[k])).join(", ") + "}" : Object.is(v, -0) ? "-0" : String(v);\n';

let n = 0;
export const uid = (p) => p + "-" + (++n) + Math.random().toString(36).slice(2, 5);

export function exprField(label, value, onEnter) {
  const id = uid("ex");
  const input = h("input", { id, type: "text", class: "mono", value, spellcheck: "false", autocomplete: "off" });
  input.addEventListener("keydown", (e) => { if (e.key === "Enter") onEnter(); });
  return { input, el: h("div", { class: "field" }, h("label", { for: id }, label), input) };
}

export function chips(label, items, onPick) {
  const box = h("div", { class: "chips", role: "group", "aria-label": label });
  items.forEach((p) => box.append(h("button", { type: "button", class: "chip mono", onclick: () => onPick(p) }, Array.isArray(p) ? p.join("  ·  ") : (p.label || p))));
  return box;
}

export function table(rows) {
  return h("table", { class: "kv-table" }, h("tbody", {}, rows.map(([k, v, cls]) => h("tr", {}, h("th", { scope: "row" }, k), h("td", { class: "mono" + (cls ? " " + cls : "") }, v)))));
}

// A table with a header row; each cell is text, or [text, class].
export function grid(headers, rows, caption) {
  const cell = (tag, c) => Array.isArray(c) ? h(tag, { class: "mono " + (c[1] || "") }, c[0]) : h(tag, { class: tag === "td" ? "mono" : "" }, String(c));
  return h("div", { class: "table-wrap" }, h("table", { class: "grid-table" }, caption ? h("caption", { class: "small muted" }, caption) : "",
    h("thead", {}, h("tr", {}, headers.map((x) => h("th", { scope: "col" }, x)))),
    h("tbody", {}, rows.map((r) => h("tr", {}, r.map((c) => cell("td", c)))))));
}

// Runs code whose last console line is a JSON report; returns the parsed report or shows the error.
export async function report(code, errHost) {
  errHost.innerHTML = "";
  const r = await runJS(code, { timeoutMs: 2000 });
  if (r.error) { renderError(errHost, r.error); return null; }
  const last = r.output[r.output.length - 1];
  try { return JSON.parse(last.text); } catch (e) { renderError(errHost, { name: "Error", message: "The object could not read the result." }); return null; }
}
export { h, announce, runJS, renderError };
