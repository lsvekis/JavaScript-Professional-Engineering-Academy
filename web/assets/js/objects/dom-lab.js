// Shared mount for the Level 3 browser learning objects: pick a program (HTML + CSS + JavaScript), edit it and run it
// in the sandboxed preview. Options add a storage view with a simulated reload, or preview widths.
import { h, announce, grid } from "./kit.js";
import { createRunPanel } from "../components/runpanel.js";

export function mountDomLab(host, cfg, opts = {}) {
  host.innerHTML = "";
  const programs = cfg.programs || [];
  const note = h("p", { class: "feedback ok lab-note", "aria-live": "polite" });
  const stage = h("div", { class: "dom-lab" });
  const extra = h("div", { class: "lab-extra" });
  const box = h("div", { class: "chips", role: "group", "aria-label": "Programs to explore" });
  let panel = null, frameWidth = null;
  host.append(programs.length > 1 ? box : "", note, stage, extra);

  function renderStorage(storage) {
    if (!opts.storage) return;
    extra.innerHTML = "";
    const rows = [];
    for (const area of ["local", "session"]) for (const [k, v] of Object.entries((storage && storage[area]) || {})) rows.push([area + "Storage", k, v]);
    extra.append(h("h3", {}, "Storage after the run"),
      rows.length ? grid(["Area", "Key", "Value (always a string)"], rows) : h("p", { class: "small muted" }, "Nothing is stored yet."),
      h("div", { class: "runbar" },
        h("button", { type: "button", class: "primary", onclick: () => { announce("Reloading the page with the stored data."); panel.run(); } }, "Simulate a page reload"),
        h("button", { type: "button", class: "btn-sm", onclick: () => { panel.state.storage = null; renderStorage(null); announce("Storage cleared."); } }, "Clear storage")),
      h("p", { class: "small muted" }, "The preview keeps storage in memory for this page. A reload runs the program again with the stored data, the way a real page would find it in localStorage."));
  }

  function widthBar() {
    if (!opts.widths) return null;
    const bar = h("div", { class: "chips", role: "group", "aria-label": "Preview width" });
    opts.widths.forEach(([label, px]) => {
      const b = h("button", { type: "button", class: "chip", "aria-pressed": String(px === frameWidth) }, label);
      b.addEventListener("click", () => {
        frameWidth = px;
        bar.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
        if (panel && panel.frame) { panel.frame.style.width = px ? Math.min(px, stage.clientWidth || px) + "px" : ""; panel.frame.style.maxWidth = "100%"; }
        announce("Preview width: " + label);
      });
      bar.append(b);
    });
    return bar;
  }

  function pick(p, btn) {
    box.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
    note.textContent = p.note || "";
    stage.innerHTML = "";
    const wb = widthBar(); if (wb) stage.append(wb);
    const ph = h("div"); stage.append(ph);
    panel = createRunPanel(ph, { env: "dom", code: p.js, html: p.html || "", css: p.css || "", filename: "app.js", label: cfg.title + ": " + p.label, showDownload: false, showVisualize: false,
      onStorage: () => renderStorage(panel.state.storage), onResult: () => renderStorage(panel.state.storage) });
    if (opts.storage) renderStorage(null);
    if (frameWidth && panel.frame) panel.frame.style.width = frameWidth + "px";
    return panel.run();
  }
  programs.forEach((p) => { const b = h("button", { type: "button", class: "chip", "aria-pressed": "false" }, p.label); b.addEventListener("click", () => pick(p, b)); box.append(b); });
  return programs.length ? pick(programs[0], box.querySelector("button")) : null;
}
