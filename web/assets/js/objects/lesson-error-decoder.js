// Lesson 5 visual: Error message decoder. Splits a message into its parts and explains it, then lets the
// learner reproduce the error in the sandbox to see the real message.
import { h } from "../core/dom.js";
import { explainError } from "../components/errors.js";
import { runJS } from "../execution/client.js";

export const SAMPLES = [
  { label: "Missing closing quote", code: 'console.log("Welcome);' },
  { label: "Misspelled variable", code: "const total = 10;\nconsole.log(totl);" },
  { label: "Calling something that is not a function", code: "const price = 25;\nprice();" },
  { label: "Reading a property of undefined", code: "let cart;\nconsole.log(cart.items);" },
  { label: "Assigning to a constant", code: "const tax = 0.1;\ntax = 0.2;" },
  { label: "Unexpected end of input", code: "function total() {\n  return 5;\n" },
];
export function parseMessage(text) {
  const m = /^\s*(?:Uncaught\s+)?([A-Z][A-Za-z]*Error)\s*:\s*(.*?)(?:\s+(?:on|at)\s+line\s+(\d+))?\s*$/s.exec(text || "");
  return m ? { name: m[1], message: m[2], line: m[3] ? Number(m[3]) : null } : null;
}
export function mount(host) {
  host.innerHTML = "";
  const sel = h("select", { id: "ed-sample" }, h("option", { value: "" }, "Choose an example error…"), SAMPLES.map((s, i) => h("option", { value: String(i) }, s.label)));
  const ta = h("textarea", { id: "ed-text", rows: "2", class: "mono", spellcheck: "false", placeholder: "Or paste a message, for example: ReferenceError: totl is not defined" });
  const decode = h("button", { type: "button", class: "primary" }, "Decode");
  const codeBox = h("pre", { class: "static-code", hidden: true });
  const out = h("div", { "aria-live": "polite" });
  host.append(h("div", { class: "grid-2" }, h("div", { class: "field" }, h("label", { for: "ed-sample" }, "Reproduce a real error"), sel), h("div", { class: "field" }, h("label", { for: "ed-text" }, "Error message"), ta)), h("div", { class: "runbar" }, decode), codeBox, out);
  sel.addEventListener("change", async () => {
    const s = SAMPLES[Number(sel.value)]; if (!s) return;
    codeBox.hidden = false; codeBox.textContent = s.code;
    const r = await runJS(s.code, { timeoutMs: 2000 });
    if (r.error) { ta.value = r.error.name + ": " + r.error.message + (r.error.line ? " on line " + r.error.line : ""); show(); }
  });
  decode.addEventListener("click", show);
  function show() {
    out.innerHTML = "";
    const p = parseMessage(ta.value);
    if (!p) { out.append(h("p", { class: "feedback no" }, "Start with the error name, for example TypeError: … . The name is the word ending in Error.")); return; }
    const ex = explainError(p);
    out.append(h("div", { class: "table-wrap" }, h("table", {}, h("tbody", {},
      h("tr", {}, h("th", { scope: "row" }, "Error type"), h("td", {}, h("code", {}, p.name))),
      h("tr", {}, h("th", { scope: "row" }, "Message"), h("td", {}, h("code", {}, p.message))),
      h("tr", {}, h("th", { scope: "row" }, "Line"), h("td", {}, p.line ? String(p.line) + " (look there first, then one line above)" : "Not given")),
      h("tr", {}, h("th", { scope: "row" }, "What it means"), h("td", {}, h("strong", {}, ex.title + ". "), ex.say)),
      h("tr", {}, h("th", { scope: "row" }, "Try this"), h("td", {}, ex.fix))))),
      h("h4", {}, "Investigation plan"), h("ol", {}, ex.plan.map((s) => h("li", {}, s))));
  }
}
