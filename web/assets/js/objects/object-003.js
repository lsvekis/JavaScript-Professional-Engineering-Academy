// Learning object 003: String manipulation laboratory. Applies a string method to your text in the sandbox and shows every index.
import { h, announce, exprField, chips, table, report, FMT } from "./kit.js";

const METHODS = [
  { m: "length", args: [], prop: true, note: "Number of characters (UTF-16 units). The last index is length - 1." },
  { m: "toUpperCase", args: [], note: "Returns a new string; the original is unchanged." },
  { m: "toLowerCase", args: [], note: "Use before comparing user input." },
  { m: "trim", args: [], note: "Removes spaces, tabs and new lines from both ends only." },
  { m: "at", args: ["-1"], note: "Negative indexes count from the end." },
  { m: "slice", args: ["0", "5"], note: "From the start index up to, but not including, the end index." },
  { m: "indexOf", args: ['"a"'], note: "Position of the first match, or -1 when it is not found." },
  { m: "includes", args: ['"a"'], note: "true or false. Case-sensitive." },
  { m: "replace", args: ['"a"', '"4"'], note: "Replaces only the first match; replaceAll replaces every one." },
  { m: "replaceAll", args: ['"a"', '"4"'], note: "Replaces every match." },
  { m: "split", args: ['" "'], note: "Cuts the string into an array at each separator." },
  { m: "padStart", args: ["12", '"."'], note: "Adds characters at the start until the length is reached." },
];

export function mount(host, cfg) {
  host.innerHTML = "";
  const text = exprField("Text (as a string literal)", cfg.text || '"  Ada Lovelace  "', go);
  const sel = h("select", { id: "slab-m", "aria-label": "String method" }, METHODS.map((x, i) => h("option", { value: String(i) }, x.prop ? "." + x.m : "." + x.m + "()")));
  const args = exprField("Arguments (comma separated)", "", go);
  sel.addEventListener("change", () => { args.input.value = METHODS[sel.value].args.join(", "); go(); });
  const btn = h("button", { type: "button", class: "primary", onclick: go }, "Apply");
  const ruler = h("div", { class: "str-ruler", "aria-label": "Characters and their indexes" });
  const out = h("div", { "aria-live": "polite" }), err = h("div"), note = h("p", { class: "small muted" });
  host.append(text.el, h("div", { class: "field" }, h("label", { for: "slab-m" }, "Method"), h("div", { class: "row" }, sel, btn)), args.el,
    chips("Example texts", cfg.presets || ['"  Ada Lovelace  "', '"banana"', '"SAVE10"', '"red,green,blue"'], (p) => { text.input.value = p; go(); }),
    h("h3", {}, "Characters and indexes"), ruler, h("h3", {}, "Result"), out, note, err);
  async function go() {
    const M = METHODS[sel.value];
    const call = M.prop ? "__s." + M.m : "__s." + M.m + "(" + args.input.value + ")";
    const code = FMT + "const __s = (\n" + text.input.value + "\n);\nif (typeof __s !== \"string\") throw new TypeError(\"Enter a string literal, for example \\\"hello\\\"\");\nconst __r = " + call + ";\nconsole.log(JSON.stringify({ chars: [...__s], expr: " + JSON.stringify("text" + call.slice(3)) + ", value: __f(__r), type: Array.isArray(__r) ? \"array\" : typeof __r, after: __f(__s) }));\n";
    out.innerHTML = ""; ruler.innerHTML = ""; note.textContent = M.note;
    const r = await report(code, err); if (!r) return;
    r.chars.forEach((c, i) => ruler.append(h("span", { class: "str-cell" }, h("b", { class: "mono" }, c === " " ? "␣" : c), h("small", {}, String(i)))));
    out.append(table([["Expression", r.expr], ["Result", r.value, "ok-text"], ["Result type", r.type], ["Original text afterwards", r.after]]));
    announce("Result " + r.value);
  }
  args.input.value = METHODS[0].args.join(", ");
  return go();
}
