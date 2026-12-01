// Learning object 011: For-loop execution explorer. Builds a for loop from your settings, runs it in the sandbox and lists every condition check.
import { h, announce, table, report, renderError } from "./kit.js";
import { highlight } from "../components/highlight.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const s = cfg.start ?? 1, e = cfg.end ?? 5, st = cfg.step ?? "i++", op = cfg.op ?? "<=";
  const mk = (id, label, value, w) => { const i = h("input", { id, type: "text", class: "mono", value: String(value), spellcheck: "false", style: w ? "max-width:" + w : null }); i.addEventListener("input", sched); return [i, h("div", { class: "field" }, h("label", { for: id }, label), i)]; };
  const [start, f1] = mk("fle-start", "Start: let i =", s, "8em");
  const opSel = h("select", { id: "fle-op" }, ["<", "<=", ">", ">=", "!=="].map((o) => h("option", { value: o, selected: o === op }, o))); opSel.addEventListener("change", sched);
  const [end, f2] = mk("fle-end", "Condition: i … ", e, "8em");
  const [step, f3] = mk("fle-step", "Update", st, "10em");
  const codeEl = h("pre", { class: "static-code", tabindex: "0", "aria-label": "Generated loop" });
  const steps = h("ol", { class: "fle-steps", "aria-live": "polite" }), sum = h("div"), err = h("div");
  host.append(h("div", { class: "fields-grid" }, f1, h("div", { class: "field" }, h("label", { for: "fle-op" }, "Comparison"), opSel), f2, f3), h("h3", {}, "The loop"), codeEl, sum, h("h3", {}, "Every check of the condition"), steps, err);
  let t = null; function sched() { clearTimeout(t); t = setTimeout(go, 250); }
  async function go() {
    const loop = "for (let i = " + start.value.trim() + "; i " + opSel.value + " " + end.value.trim() + "; " + step.value.trim() + ") {\n  console.log(i);\n}";
    codeEl.innerHTML = highlight(loop, "js");
    const code = "const __log = []; let __checks = 0, __body = 0;\nfor (let i = " + start.value.trim() + "; (__checks++, __log.push([i, i " + opSel.value + " (" + end.value.trim() + ")]), i " + opSel.value + " (" + end.value.trim() + ")); " + step.value.trim() + ") {\n  __body++; if (__body > 200) break;\n}\nconsole.log(JSON.stringify({ log: __log.slice(0, 60), checks: __checks, body: __body }));\n";
    steps.innerHTML = ""; sum.innerHTML = "";
    const r = await report(code, err); if (!r) return;
    r.log.forEach(([i, ok]) => steps.append(h("li", { class: ok ? "" : "muted" }, h("code", {}, "i = " + i), " → condition is ", h("strong", { class: ok ? "ok-text" : "no-text" }, String(ok)), ok ? ", the body runs" : ", the loop ends")));
    const runaway = r.body > 200;
    sum.append(table([["Body ran", runaway ? "more than 200 times (stopped by the explorer: likely an infinite loop)" : r.body + " time" + (r.body === 1 ? "" : "s")], ["Condition checked", runaway ? "–" : r.checks + " times (always one more than the body)"]]));
    announce(runaway ? "The loop does not stop" : "The body ran " + r.body + " times");
  }
  return go();
}
