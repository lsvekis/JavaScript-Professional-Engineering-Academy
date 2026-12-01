// Shared mount for the callback visualizers (objects 020-022): runs map, filter, reduce or forEach in the sandbox and records every call of your callback.
import { h, announce, exprField, chips, grid, report, FMT } from "./kit.js";

const MODES = {
  map: { fn: "(price) => price * 2", note: "map calls the function once per item and puts each returned value in a new array of the same length." },
  filter: { fn: "(price) => price >= 20", note: "filter keeps the items whose callback returns a truthy value, in their original order." },
  reduce: { fn: "(total, price) => total + price", init: "0", note: "reduce passes the previous return value (the accumulator) into the next call. The last return value is the result." },
  forEach: { fn: "(price, i) => console.log(i, price)", note: "forEach calls the function for each item and always returns undefined; use it for side effects." },
};

export function mountCallbacks(host, cfg, mode0) {
  host.innerHTML = "";
  let mode = cfg.mode || mode0;
  const arr = exprField("Array", cfg.start || "[12, 25, 8, 40]", go);
  const fn = exprField("Callback", cfg.fn || MODES[mode].fn, go);
  const init = exprField("Initial value (reduce only; leave empty for none)", cfg.init != null ? cfg.init : "0", go);
  const modeBox = h("div", { class: "chips", role: "group", "aria-label": "Array method" });
  Object.keys(MODES).forEach((m) => modeBox.append(h("button", { type: "button", class: "chip mono", "aria-pressed": String(m === mode), onclick: (e) => { mode = m; fn.input.value = MODES[m].fn; modeBox.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b === e.currentTarget))); go(); } }, "." + m + "()")));
  const out = h("div", { "aria-live": "polite" }), err = h("div"), result = h("p", { class: "feedback ok" }), note = h("p", { class: "small muted" });
  host.append(modeBox, arr.el, fn.el, init.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Run")),
    cfg.presets ? chips("Examples", cfg.presets.map((p) => p.label), (label) => { const p = cfg.presets.find((x) => x.label === label); arr.input.value = p.start; fn.input.value = p.fn; if (p.init != null) init.input.value = p.init; go(); }) : "",
    h("h3", {}, "Every call of your callback"), out, result, note, err);
  async function go() {
    init.el.hidden = mode !== "reduce";
    const iv = init.input.value.trim();
    const rec = mode === "reduce"
      ? "const __res = __a.reduce((acc, v, i) => { const r = __cb(acc, v, i, __a); __rows.push([__f(acc), __f(v), String(i), __f(r)]); return r; }" + (iv ? ", (\n" + iv + "\n)" : "") + ");\n"
      : "const __res = __a." + mode + "((v, i) => { const r = __cb(v, i, __a); __rows.push([String(i), __f(v), __f(r)" + (mode === "filter" ? ", r ? \"kept\" : \"dropped\"" : "") + "]); return r; });\n";
    const code = FMT + "const __a = (\n" + arr.input.value + "\n);\nif (!Array.isArray(__a)) throw new TypeError(\"Enter an array literal\");\nconst __cb = (\n" + fn.input.value + "\n);\nconst __rows = [];\n" + rec +
      "console.log(JSON.stringify({ rows: __rows, res: __f(__res), orig: __f(__a) }));\n";
    out.innerHTML = ""; note.textContent = MODES[mode].note;
    const r = await report(code, err); if (!r) { result.textContent = ""; return; }
    const head = mode === "reduce" ? ["Accumulator in", "Item", "Index", "Returned (next accumulator)"] : mode === "filter" ? ["Index", "Item", "Callback returned", "Outcome"] : ["Index", "Item", "Callback returned"];
    const rows = r.rows.map((row) => row.map((c, j) => (mode === "filter" && j === 3) ? [c, c === "kept" ? "ok-text" : "no-text"] : c));
    out.append(r.rows.length ? grid(head, rows) : h("p", { class: "muted" }, "The callback was never called (empty array" + (mode === "reduce" ? ", so reduce returned the initial value" : "") + ")."));
    result.textContent = "." + mode + "() returned " + r.res + " after " + r.rows.length + " call" + (r.rows.length === 1 ? "" : "s") + ". The original array is still " + r.orig + ".";
    announce(result.textContent);
  }
  return go();
}
