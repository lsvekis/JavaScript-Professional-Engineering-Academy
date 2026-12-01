// Visualizer workspace: presets, #code= links from Run panels, and the stepper.
import { mountStepper } from "../components/stepper.js";
import { h } from "../core/dom.js";

export function mount(host, data) {
  host.innerHTML = "";
  const presets = data.presets || [];
  let code = presets[0] ? presets[0].code : "";
  const m = /#code=([^&]+)/.exec(location.hash);
  if (m) { try { code = decodeURIComponent(escape(atob(decodeURIComponent(m[1])))); } catch (e) {} }
  const chips = h("div", { class: "chips", role: "group", "aria-label": "Example programs" });
  const stage = h("div");
  host.append(chips, stage);
  const s = mountStepper(stage, { code, label: "Code to visualize" });
  presets.forEach((p) => chips.append(h("button", { type: "button", class: "chip", onclick: () => { s.setCode(p.code); s.run(); } }, p.title)));
  s.run();
  return s;
}
