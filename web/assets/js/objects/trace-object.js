// Shared mount for trace-based learning objects: pick a program, then step through a real traced run of it.
import { h } from "../core/dom.js";
import { mountStepper } from "../components/stepper.js";

export function mountTrace(host, cfg, fallback) {
  host.innerHTML = "";
  const programs = cfg.programs && cfg.programs.length ? cfg.programs : [{ label: "Example", code: cfg.code || fallback }];
  const stage = h("div");
  let current = null;
  const pick = (p, btn) => {
    box.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
    current = mountStepper(stage, { code: p.code, label: p.label, compact: false }); current.run();
  };
  const box = h("div", { class: "chips", role: "group", "aria-label": "Programs to explore" });
  programs.forEach((p, i) => { const b = h("button", { type: "button", class: "chip", "aria-pressed": "false" }, p.label); b.addEventListener("click", () => pick(p, b)); box.append(b); });
  host.append(programs.length > 1 ? box : "", stage);
  pick(programs[0], box.querySelector("button"));
  return current;
}
