// Learning object 013: Nested-loop pattern builder. Generates a nested loop, runs it in the sandbox and shows the pattern and iteration counts.
import { h, announce, table, report } from "./kit.js";
import { highlight } from "../components/highlight.js";

const PATTERNS = {
  rectangle: { label: "Rectangle of *", inner: "c <= COLS", cell: '"*"' },
  triangle: { label: "Right triangle", inner: "c <= r", cell: '"*"' },
  inverted: { label: "Upside-down triangle", inner: "c <= ROWS - r + 1", cell: '"*"' },
  times: { label: "Multiplication grid", inner: "c <= COLS", cell: 'String(r * c).padStart(4)' },
  seats: { label: "Seat labels", inner: "c <= COLS", cell: '"ABCDEFGHIJ"[r - 1] + c + " "' },
  checker: { label: "Checkerboard", inner: "c <= COLS", cell: '(r + c) % 2 === 0 ? "#" : "."' },
};
export function mount(host, cfg) {
  host.innerHTML = "";
  const num = (id, label, v) => { const i = h("input", { id, type: "number", min: "1", max: "10", value: String(v) }); i.addEventListener("input", go); return [i, h("div", { class: "field" }, h("label", { for: id }, label), i)]; };
  const [rows, f1] = num("nlp-rows", "Rows (outer loop)", cfg.rows || 4), [cols, f2] = num("nlp-cols", "Columns (inner loop)", cfg.cols || 5);
  const sel = h("select", { id: "nlp-pat" }, Object.entries(PATTERNS).map(([k, p]) => h("option", { value: k, selected: k === (cfg.pattern || "triangle") }, p.label))); sel.addEventListener("change", go);
  const codeEl = h("pre", { class: "static-code", tabindex: "0", "aria-label": "Generated nested loop" });
  const out = h("pre", { class: "pattern-out", "aria-live": "polite", "aria-label": "Pattern output" }), sum = h("div"), err = h("div");
  host.append(h("div", { class: "fields-grid" }, f1, f2, h("div", { class: "field" }, h("label", { for: "nlp-pat" }, "Pattern"), sel)), h("h3", {}, "The program"), codeEl, h("h3", {}, "Output"), out, sum, err);
  async function go() {
    const R = Math.max(1, Math.min(10, Number(rows.value) || 1)), C = Math.max(1, Math.min(10, Number(cols.value) || 1)), P = PATTERNS[sel.value];
    const prog = "const ROWS = " + R + ";\nconst COLS = " + C + ";\nfor (let r = 1; r <= ROWS; r++) {\n  let line = \"\";\n  for (let c = 1; " + P.inner + "; c++) {\n    line += " + P.cell + ";\n  }\n  console.log(line);\n}";
    codeEl.innerHTML = highlight(prog, "js");
    const code = "const __lines = []; let __inner = 0;\n" + prog.replace("line += ", "__inner++; line += ").replace("console.log(line);", "__lines.push(line);") + "\nconsole.log(JSON.stringify({ lines: __lines, inner: __inner }));\n";
    const r = await report(code, err); if (!r) return;
    out.textContent = r.lines.join("\n"); sum.innerHTML = "";
    sum.append(table([["Outer loop ran", R + " times"], ["Inner body ran", r.inner + " times in total"], ["Rule", P.inner === "c <= COLS" ? R + " × " + C + " = " + R * C : "The inner limit depends on r, so each row has a different length"]]));
    announce("Inner body ran " + r.inner + " times");
  }
  return go();
}
