// Learning object 017: Array indexing visualizer. Shows every element with its positive and negative index and evaluates indexing expressions.
import { h, announce, exprField, chips, table, report, FMT } from "./kit.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const arr = exprField("Array", cfg.start || "[\"red\", \"green\", \"blue\", \"gold\"]", go);
  const idx = exprField("Index", cfg.index != null ? String(cfg.index) : "1", go);
  const cells = h("div", { class: "arr-cells", "aria-label": "Elements with their indexes" });
  const out = h("div", { "aria-live": "polite" }), err = h("div"), verdict = h("p", { class: "feedback" });
  host.append(h("div", { class: "fields-grid" }, arr.el, idx.el), h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Show")),
    chips("Try an index", ["0", "2", "-1", "4", "arr.length - 1", "arr.length"], (p) => { idx.input.value = p; go(); }), h("h3", {}, "Elements"), cells, verdict, out, err);
  async function go() {
    const code = FMT + "const arr = (\n" + arr.input.value + "\n);\nif (!Array.isArray(arr)) throw new TypeError(\"Enter an array literal\");\nconst __i = (\n" + idx.input.value + "\n);\n" +
      "console.log(JSON.stringify({ items: arr.map(__f), i: __f(__i), n: Number(__i), br: __f(arr[__i]), at: Number.isInteger(Number(__i)) ? __f(arr.at(Number(__i))) : \"(not an integer)\", len: arr.length }));\n";
    out.innerHTML = ""; cells.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    const hit = r.n >= 0 ? r.n : r.len + r.n;
    r.items.forEach((v, i) => cells.append(h("span", { class: "arr-cell" + (i === hit ? " hit" : "") }, h("b", { class: "mono" }, v), h("small", {}, String(i)), h("small", {}, String(i - r.len)))));
    out.append(table([["arr.length", String(r.len)], ["arr[" + r.i + "]", r.br, r.br === "undefined" ? "no-text" : "ok-text"], ["arr.at(" + r.i + ")", r.at, r.at === "undefined" ? "no-text" : "ok-text"], ["Last index", String(r.len - 1)]]));
    const neg = r.n < 0, out_ = r.n >= r.len || r.n < -r.len;
    verdict.className = "feedback " + (out_ ? "no" : "ok");
    verdict.textContent = out_ ? "Index " + r.i + " is outside the array, so both reads give undefined. The last index is length - 1 = " + (r.len - 1) + "." : neg ? "Square brackets do not count from the end: arr[" + r.i + "] is undefined, but arr.at(" + r.i + ") reads from the end." : "Indexes start at 0, so arr[" + r.i + "] is element number " + (r.n + 1) + ".";
    announce(verdict.textContent);
  }
  return go();
}
