// Learning object 037: CSS selector explorer. Runs querySelectorAll on HTML parsed with DOMParser (no scripts run)
// and lists the matches in document order; querySelector's result is the first of them.
import { h, announce, chips, exprField, grid } from "./kit.js";

const HTML = "<main id=\"shop\">\n  <h1 class=\"title\">Shop</h1>\n  <ul class=\"products\">\n    <li class=\"item\" data-id=\"1\">Lamp <span class=\"price\">$35</span></li>\n    <li class=\"item sale\" data-id=\"2\">Mug <span class=\"price\">$8</span></li>\n    <li class=\"item\" data-id=\"3\">Desk <span class=\"price\">$220</span></li>\n  </ul>\n  <button class=\"buy\" disabled>Buy</button>\n  <a href=\"/help\" class=\"link\">Help</a>\n</main>";

export function mount(host, cfg) {
  host.innerHTML = "";
  const id = "se-" + Math.random().toString(36).slice(2, 7);
  const ta = h("textarea", { id, class: "mono", rows: "8", spellcheck: "false" }); ta.value = cfg.start || HTML;
  const sel = exprField("Selector", cfg.selector || ".item", go);
  const out = h("div", { "aria-live": "polite" }), fb = h("p", { class: "feedback" });
  host.append(h("div", { class: "field" }, h("label", { for: id }, "HTML"), ta), sel.el,
    h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Find matches")),
    chips("Selectors", cfg.selectors || ["li", ".item", ".item.sale", "#shop .price", "ul > li:first-child", "[data-id=\"3\"]", "li:not(.sale)", "button:disabled", "a[href^=\"/\"]", ".missing", "li["], (p) => { sel.input.value = p; go(); }), fb, out);
  function go() {
    out.innerHTML = "";
    const doc = new DOMParser().parseFromString(ta.value, "text/html");
    let found;
    try { found = [...doc.body.querySelectorAll(sel.input.value)]; }
    catch (e) { fb.className = "feedback no"; fb.textContent = "SyntaxError: \"" + sel.input.value + "\" is not a valid selector, so querySelector and querySelectorAll throw."; announce(fb.textContent); return; }
    fb.className = "feedback " + (found.length ? "ok" : "no");
    fb.textContent = found.length ? found.length + " match" + (found.length === 1 ? "" : "es") + " in document order. querySelector would return the first; querySelectorAll returns all " + found.length + "." : "No matches: querySelector returns null and querySelectorAll returns an empty NodeList.";
    if (found.length) out.append(grid(["#", "Element", "Text"], found.map((el, i) => [String(i), "<" + el.tagName.toLowerCase() + [...el.attributes].map((a) => " " + a.name + "=\"" + a.value + "\"").join("") + ">", el.textContent.trim().replace(/\s+/g, " ")])));
    announce(fb.textContent);
  }
  go();
}
