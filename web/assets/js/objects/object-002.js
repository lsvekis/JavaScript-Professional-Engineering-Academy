// Learning object 002: Data type inspector. The expression is evaluated in the sandbox, never on this page.
import { h, announce } from "../core/dom.js";
import { runJS } from "../execution/client.js";
import { renderError } from "../components/runpanel.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const id = "dti-" + Math.random().toString(36).slice(2, 7);
  const input = h("input", { id, type: "text", class: "mono", value: (cfg.presets || ["42"])[1] || "42", spellcheck: "false", autocomplete: "off" });
  const btn = h("button", { type: "button", class: "primary" }, "Inspect");
  const presets = h("div", { class: "chips", role: "group", "aria-label": "Example expressions" });
  (cfg.presets || []).forEach((p) => presets.append(h("button", { type: "button", class: "chip mono", onclick: () => { input.value = p; inspect(); } }, p)));
  const table = h("table", { class: "kv-table" }); const err = h("div");
  host.append(h("div", { class: "field" }, h("label", { for: id }, "JavaScript expression"), h("div", { class: "row" }, input, btn)), presets, h("div", { class: "table-wrap", "aria-live": "polite" }, table), err);
  async function inspect() {
    const expr = input.value.trim(); if (!expr) return;
    const code = "const __v = (\n" + expr + "\n);\n" +
      "const __r = { typeof: typeof __v, isArray: Array.isArray(__v), truthy: !!__v, };\n" +
      "try { __r.number = String(Number(__v)); } catch (e) { __r.number = e.name; }\n" +
      "try { __r.string = JSON.stringify(String(__v)); } catch (e) { __r.string = e.name; }\n" +
      "console.log(JSON.stringify(__r));\nconsole.log(__v);\n";
    const r = await runJS(code, { timeoutMs: 2000 });
    renderError(err, r.error); table.innerHTML = "";
    if (r.error || r.output.length < 2) return;
    const info = JSON.parse(r.output[0].text);
    const rows = [["Expression", expr], ["Console shows", r.output.slice(1).map((l) => l.text).join("\n")], ["typeof", JSON.stringify(info.typeof)], ["Array.isArray", String(info.isArray)], ["Truthy in an if?", info.truthy ? "true (truthy)" : "false (falsy)"], ["Number(value)", info.number], ["String(value)", info.string]];
    table.append(h("tbody", {}, rows.map(([k, v]) => h("tr", {}, h("th", { scope: "row" }, k), h("td", { class: "mono" }, v)))));
    announce("typeof is " + info.typeof);
  }
  btn.addEventListener("click", inspect);
  input.addEventListener("keydown", (e) => { if (e.key === "Enter") inspect(); });
  return inspect();
}
