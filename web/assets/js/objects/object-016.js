// Learning object 016: Array operation explorer. Applies one array operation in the sandbox and shows the return value, the array before and after, and whether the original changed.
import { h, announce, exprField, chips, table, report, FMT } from "./kit.js";

const OPS = [
  [".push(\"kiwi\")", "Adds to the end and returns the new length."],
  [".pop()", "Removes the last item and returns it."],
  [".unshift(\"kiwi\")", "Adds to the start and returns the new length."],
  [".shift()", "Removes the first item and returns it."],
  [".splice(1, 1)", "Removes (and optionally inserts) items in place; returns the removed items."],
  [".slice(1, 3)", "Copies part of the array; the original is unchanged."],
  [".concat([\"kiwi\"])", "Returns a new, longer array; the original is unchanged."],
  [".reverse()", "Reverses in place and returns the same array."],
  [".toReversed()", "Returns a reversed copy (newer engines)."],
  [".indexOf(\"pear\")", "Position of the first match, or -1."],
  [".includes(\"pear\")", "true or false."],
  [".join(\" | \")", "Builds one string from the items."],
];

export function mount(host, cfg) {
  host.innerHTML = "";
  const arr = exprField("Starting array", cfg.start || "[\"apple\", \"pear\", \"plum\"]", go);
  const op = exprField("Operation (starts with a dot)", cfg.op || OPS[0][0], go);
  const out = h("div", { "aria-live": "polite" }), err = h("div"), verdict = h("p", { class: "feedback" }), note = h("p", { class: "small muted" });
  host.append(arr.el, op.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Apply")),
    chips("Operations", OPS.map((o) => o[0]), (p) => { op.input.value = p; go(); }), verdict, out, note, err);
  async function go() {
    const code = FMT + "const __a = (\n" + arr.input.value + "\n);\nif (!Array.isArray(__a)) throw new TypeError(\"Enter an array literal, for example [1, 2, 3]\");\n" +
      "const __before = __f(__a);\nconst __r = __a" + op.input.value.trim() + ";\n" +
      "console.log(JSON.stringify({ before: __before, ret: __f(__r), same: __r === __a, after: __f(__a), changed: __before !== __f(__a), type: Array.isArray(__r) ? \"array\" : typeof __r }));\n";
    out.innerHTML = "";
    const known = OPS.find((o) => o[0] === op.input.value.trim()); note.textContent = known ? known[1] : "";
    const r = await report(code, err); if (!r) return;
    out.append(table([["Array before", r.before], ["Returned value", r.ret + "   (" + r.type + (r.same ? ", the same array" : "") + ")", "ok-text"], ["Array after", r.after, r.changed ? "no-text" : ""]]));
    verdict.className = "feedback " + (r.changed ? "no" : "ok");
    verdict.textContent = r.changed ? "This operation changed (mutated) the original array." : "The original array is unchanged: this operation does not mutate.";
    announce(verdict.textContent);
  }
  return go();
}
