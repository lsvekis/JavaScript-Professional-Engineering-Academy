// Learning object 005: Mathematical expression evaluator. The expression is parsed with Acorn to show
// its grouping; every sub-expression's value is computed by running it in the sandbox.
import { h, announce } from "../core/dom.js";
import { runJS, BASE } from "../execution/client.js";
import { renderError } from "../components/runpanel.js";

let acornReady = null;
export function loadAcorn() {
  if (globalThis.acorn) return Promise.resolve(globalThis.acorn);
  if (!acornReady) acornReady = new Promise((res, rej) => { const s = document.createElement("script"); s.src = BASE + "assets/vendor/acorn.min.js"; s.onload = () => res(globalThis.acorn); s.onerror = rej; document.head.append(s); });
  return acornReady;
}
const OK = new Set(["BinaryExpression", "UnaryExpression", "Literal"]);
export function analyse(acorn, src) {
  const ast = acorn.parseExpressionAt(src, 0, { ecmaVersion: "latest" });
  if (ast.end < src.trim().length) throw new SyntaxError("Unexpected text after the expression at position " + (ast.end + 1) + ".");
  const order = [];
  const walk = (n) => {
    if (!OK.has(n.type) || (n.type === "Literal" && typeof n.value !== "number")) throw new TypeError("This evaluator accepts numbers, + - * / % ** and parentheses only (found " + n.type + ").");
    if (n.type === "BinaryExpression") { walk(n.left); walk(n.right); n.step = order.push(n); }
    else if (n.type === "UnaryExpression") { walk(n.argument); n.step = order.push(n); }
    return n;
  };
  walk(ast);
  return { ast, order };
}
export function mount(host, cfg) {
  host.innerHTML = "";
  const input = h("input", { id: "mee-input", type: "text", class: "mono wide", value: (cfg.presets || ["4 + 6 * 2"])[0], spellcheck: "false", autocomplete: "off" });
  const btn = h("button", { type: "button", class: "primary" }, "Evaluate");
  const chips = h("div", { class: "chips", role: "group", "aria-label": "Example expressions" });
  (cfg.presets || []).forEach((p) => chips.append(h("button", { type: "button", class: "chip mono", onclick: () => { input.value = p; go(); } }, p)));
  const tree = h("div", { class: "etree", "aria-hidden": "true" }); const steps = h("ol", { class: "esteps", "aria-live": "polite" }); const err = h("div");
  host.append(h("div", { class: "field" }, h("label", { for: "mee-input" }, "Arithmetic expression"), h("div", { class: "row" }, input, btn)), chips, h("div", { class: "grid-2" }, h("section", { class: "panel" }, h("h3", {}, "Grouping tree"), tree), h("section", { class: "panel" }, h("h3", {}, "Order of evaluation"), steps)), err);
  async function go() {
    err.innerHTML = ""; tree.innerHTML = ""; steps.innerHTML = "";
    const src = input.value.trim(); if (!src) return;
    let a; try { a = analyse(await loadAcorn(), src); } catch (e) { renderError(err, { name: e.name, message: String(e.message).replace(/\s*\(\d+:\d+\)$/, "") }); return; }
    const parts = a.order.map((n) => "(" + src.slice(n.start, n.end) + ")");
    const r = await runJS("console.log(JSON.stringify([" + parts.join(",") + "].map(String)));\nconsole.log(" + src + ");", { timeoutMs: 2000 });
    if (r.error) return renderError(err, r.error);
    const vals = JSON.parse(r.output[0].text);
    const node = (n) => {
      if (n.type === "Literal") return h("div", { class: "enode leaf mono" }, n.raw);
      const v = vals[n.step - 1];
      const kids = n.type === "BinaryExpression" ? [node(n.left), node(n.right)] : [node(n.argument)];
      return h("div", { class: "enode" }, h("div", { class: "eop" }, h("span", { class: "estep" }, String(n.step)), h("span", { class: "mono" }, n.operator), h("span", { class: "eval mono" }, "= " + v)), h("div", { class: "ekids" }, kids));
    };
    tree.append(node(a.ast));
    a.order.forEach((n, i) => steps.append(h("li", {}, h("code", {}, src.slice(n.start, n.end)), " → ", h("strong", { class: "mono" }, vals[i]))));
    if (!a.order.length) steps.append(h("li", {}, "A single number: nothing to evaluate."));
    steps.append(h("li", { class: "small" }, "Result printed by console.log: ", h("strong", { class: "mono" }, r.output[1].text)));
    announce("Result " + r.output[1].text);
  }
  btn.addEventListener("click", go);
  input.addEventListener("keydown", (e) => { if (e.key === "Enter") go(); });
  return go();
}
