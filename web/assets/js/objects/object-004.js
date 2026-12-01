// Learning object 004: Template literal builder. Builds three equivalent programs and runs each one.
import { h } from "../core/dom.js";
import { runJS } from "../execution/client.js";
import { renderError } from "../components/runpanel.js";
import { highlight } from "../components/highlight.js";

export function splitTemplate(t) {
  // → [{text}|{expr}] parts of a template body with ${ } placeholders (no nesting needed here)
  const parts = []; let i = 0;
  while (i < t.length) {
    const s = t.indexOf("${", i);
    if (s < 0) { parts.push({ text: t.slice(i) }); break; }
    if (s > i) parts.push({ text: t.slice(i, s) });
    const e = t.indexOf("}", s); if (e < 0) throw new SyntaxError("A ${ placeholder is missing its closing }.");
    parts.push({ expr: t.slice(s + 2, e).trim() }); i = e + 1;
  }
  return parts;
}
export function mount(host, cfg) {
  host.innerHTML = "";
  const fields = (cfg.fields || []).map((f) => ({ ...f }));
  const grid = h("div", { class: "fields-grid" });
  const inputs = fields.map((f, n) => { const id = "tlb-" + f.name; const inp = h("input", { id, type: "text", class: "mono", value: f.value, oninput: () => schedule() }); grid.append(h("div", { class: "field" }, h("label", { for: id }, f.name + (f.type === "number" ? " (number)" : " (text)")), inp)); return inp; });
  const tpl = h("input", { id: "tlb-template", type: "text", class: "mono wide", value: cfg.template || "", oninput: () => schedule() });
  const codeEl = h("pre", { class: "static-code", tabindex: "0", "aria-label": "Generated program" });
  const out = h("ol", { class: "tlb-out", "aria-live": "polite" }); const err = h("div");
  host.append(grid, h("div", { class: "field" }, h("label", { for: "tlb-template" }, "Template (between backticks)"), tpl), h("h3", {}, "The program"), codeEl, h("h3", {}, "What each line prints"), out, err);
  let t = null; const schedule = () => { clearTimeout(t); t = setTimeout(build, 250); };
  async function build() {
    err.innerHTML = ""; out.innerHTML = "";
    let parts; try { parts = splitTemplate(tpl.value); } catch (e) { renderError(err, { name: e.name, message: e.message }); return; }
    const decl = fields.map((f, n) => "const " + f.name + " = " + (f.type === "number" ? (inputs[n].value.trim() === "" ? "0" : inputs[n].value.trim()) : JSON.stringify(inputs[n].value)) + ";").join("\n");
    const lit = "`" + tpl.value.replace(/`/g, "\\`") + "`";
    const plus = parts.map((p) => (p.text != null ? JSON.stringify(p.text) : "(" + p.expr + ")")).join(" + ") || '""';
    const commas = parts.map((p) => (p.text != null ? (p.text.trim() ? JSON.stringify(p.text.trim()) : null) : p.expr)).filter(Boolean).join(", ");
    const code = decl + "\n\nconsole.log(" + lit + ");\nconsole.log(" + plus + ");\nconsole.log(" + commas + ");\n";
    codeEl.innerHTML = highlight(code, "js");
    const r = await runJS(code, { timeoutMs: 2000 });
    if (r.error) return renderError(err, r.error);
    const labels = ["Template literal", "+ concatenation", "console.log with commas"];
    r.output.forEach((l, n) => out.append(h("li", {}, h("span", { class: "small muted" }, (labels[n] || "") + ": "), h("code", { class: "outline" }, l.text))));
    const [a, b, c] = r.output.map((l) => l.text);
    out.append(h("li", { class: "tiny muted" }, a === b ? "The template and + versions match exactly." : "The template and + versions differ: check the spaces."), h("li", { class: "tiny muted" }, a === c ? "The commas version matches too." : "The commas version differs: console.log puts exactly one space between values."));
  }
  return build();
}
