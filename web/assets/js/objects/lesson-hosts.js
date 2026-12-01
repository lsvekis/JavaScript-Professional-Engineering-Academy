// Lesson 1 visual: sort capabilities into the JavaScript language, the browser host or the Node.js host.
import { h, announce } from "../core/dom.js";
import * as progress from "../core/progress.js";

export const ITEMS = [
  { text: "Numbers, strings and arithmetic such as 2 + 3", answer: "language", why: "Values and operators are defined by the ECMAScript language, so every host has them." },
  { text: "document.querySelector to find a button", answer: "browser", why: "The DOM is a browser API. Node.js has no page, so document does not exist there." },
  { text: "Reading a file from disk with fs.readFile", answer: "node", why: "The fs module is provided by Node.js. Pages in a browser cannot read your disk freely." },
  { text: "Functions, if statements and loops", answer: "language", why: "Control flow and functions are part of the language itself." },
  { text: "localStorage to remember a setting", answer: "browser", why: "Web Storage is a browser API." },
  { text: "Starting a web server with http.createServer", answer: "node", why: "The http module belongs to Node.js." },
  { text: "Array methods such as map and filter", answer: "language", why: "Built-in objects like Array are standard JavaScript, available everywhere." },
  { text: "alert() showing a pop-up message", answer: "browser", why: "alert belongs to the browser's window object." },
  { text: "process.argv to read command-line arguments", answer: "node", why: "process is a Node.js global." },
];
const LABEL = { language: "JavaScript language (everywhere)", browser: "Browser host", node: "Node.js host" };
export function mount(host, cfg) {
  host.innerHTML = "";
  const fs = h("div", { class: "sorter" });
  const rows = ITEMS.map((it, i) => {
    const g = h("fieldset", { class: "sort-row" }, h("legend", {}, it.text));
    Object.entries(LABEL).forEach(([k, l]) => g.append(h("label", { class: "choice inline" }, h("input", { type: "radio", name: "host-" + i, value: k }), h("span", {}, l))));
    const fb = h("p", { class: "tiny", "aria-live": "polite" }); g.append(fb); fs.append(g); return { g, fb, it };
  });
  const check = h("button", { type: "button", class: "primary" }, "Check my sorting");
  const sum = h("p", { class: "feedback", hidden: true, "aria-live": "polite" });
  check.addEventListener("click", () => {
    let right = 0, answered = 0;
    rows.forEach(({ g, fb, it }) => {
      const sel = g.querySelector("input:checked"); if (!sel) { fb.textContent = "Not sorted yet."; fb.className = "tiny muted"; return; }
      answered++; const ok = sel.value === it.answer; if (ok) right++;
      fb.className = "tiny " + (ok ? "ok-text" : "no-text"); fb.textContent = (ok ? "Correct. " : "Not quite: this belongs to the " + LABEL[it.answer] + ". ") + it.why;
    });
    sum.hidden = false; sum.className = "feedback " + (right === ITEMS.length ? "ok" : "no");
    sum.textContent = right + " of " + ITEMS.length + " sorted correctly" + (answered < ITEMS.length ? " (" + (ITEMS.length - answered) + " not sorted yet)." : ".");
    announce(sum.textContent);
    if (cfg.lesson) progress.record("object:lesson-hosts", { used: true, best: right });
  });
  host.append(fs, h("div", { class: "runbar" }, check), sum);
}
