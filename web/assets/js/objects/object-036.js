// Learning object 036: DOM tree inspector. Parses the HTML typed here with DOMParser (which never runs scripts)
// and draws the resulting tree: elements, attributes and text nodes, with an option to show whitespace-only text.
import { h, announce, chips } from "./kit.js";

const SAMPLES = [
  ["List", "<ul id=\"menu\">\n  <li>Home</li>\n  <li class=\"active\">Shop</li>\n</ul>"],
  ["Paragraph", "<p id=\"note\">Hello <b>world</b>!</p>"],
  ["Card", "<article class=\"card\">\n  <h2>Desk lamp</h2>\n  <p>$35 <span class=\"sale\">sale</span></p>\n  <button type=\"button\">Buy</button>\n</article>"],
  ["Broken markup", "<p>One<p>Two<li>Loose item"],
];

export function mount(host, cfg) {
  host.innerHTML = "";
  const id = "dt-" + Math.random().toString(36).slice(2, 7);
  const ta = h("textarea", { id, class: "mono", rows: "6", spellcheck: "false" });
  ta.value = cfg.start || SAMPLES[0][1];
  const ws = h("input", { type: "checkbox", id: id + "-ws" });
  const out = h("div", { class: "dom-tree", "aria-live": "polite" });
  const stats = h("p", { class: "feedback ok" });
  host.append(h("div", { class: "field" }, h("label", { for: id }, "HTML"), ta),
    h("div", { class: "row" }, ws, h("label", { for: id + "-ws" }, " Show whitespace-only text nodes")),
    h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: draw }, "Build the tree")),
    chips("Samples", SAMPLES.map((s) => s[0]), (label) => { ta.value = SAMPLES.find((s) => s[0] === label)[1]; draw(); }), stats, out);
  ws.addEventListener("change", draw);
  function node(n, counts) {
    if (n.nodeType === 3) {
      const blank = !n.nodeValue.trim();
      if (blank && !ws.checked) { counts.hidden++; return null; }
      counts.text++;
      return h("li", { class: "dt-text" }, h("span", { class: "badge" }, "#text"), " ", h("code", {}, JSON.stringify(n.nodeValue).replace(/\\n/g, "⏎")));
    }
    if (n.nodeType === 8) return h("li", { class: "dt-comment" }, h("span", { class: "badge" }, "#comment"), " ", n.nodeValue);
    if (n.nodeType !== 1) return null;
    counts.el++;
    const attrs = [...n.attributes].map((a) => " " + a.name + "=\"" + a.value + "\"").join("");
    const kids = [...n.childNodes].map((c) => node(c, counts)).filter(Boolean);
    return h("li", { class: "dt-el" }, h("code", {}, "<" + n.tagName.toLowerCase() + attrs + ">"), " ", h("span", { class: "small muted" }, n.children.length + " element child" + (n.children.length === 1 ? "" : "ren") + ", " + n.childNodes.length + " node" + (n.childNodes.length === 1 ? "" : "s")), kids.length ? h("ul", {}, kids) : "");
  }
  function draw() {
    const doc = new DOMParser().parseFromString(ta.value, "text/html");
    const counts = { el: 0, text: 0, hidden: 0 };
    const tree = node(doc.body, counts);
    out.innerHTML = ""; out.append(h("ul", { class: "dt-root" }, tree));
    stats.textContent = counts.el + " elements (including body) and " + counts.text + " text nodes shown" + (counts.hidden ? "; " + counts.hidden + " whitespace-only text nodes hidden." : ".") + " The browser repairs invalid markup, so the tree can differ from the HTML you typed.";
    announce(stats.textContent);
  }
  draw();
}
