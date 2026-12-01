// Accessible code editor: a native <textarea> (works with screen readers, keyboards and mobile input)
// with a highlighted overlay and line numbers. Tab indents; press Escape first to move focus with Tab.
import { highlight } from "./highlight.js";
let uid = 0;
export class Editor {
  constructor(host, { value = "", lang = "js", label = "Code editor", filename = "", onRun = null, onChange = null, readOnly = false, tools = [] } = {}) {
    this.lang = lang; this.onRun = onRun; this.onChange = onChange; this.marks = {};
    const id = "ed" + (++uid);
    host.classList.add("editor");
    host.innerHTML = '<div class="editor-head"><span class="fname"></span><span class="spacer"></span></div>' +
      '<div class="editor-body"><div class="gutter" aria-hidden="true"></div><div class="code-area"><pre aria-hidden="true"></pre>' +
      '<textarea spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" id="' + id + '" aria-describedby="' + id + '-help"></textarea></div></div>';
    this.host = host; this.head = host.querySelector(".editor-head"); this.ta = host.querySelector("textarea"); this.pre = host.querySelector("pre"); this.gutter = host.querySelector(".gutter");
    this.head.querySelector(".fname").textContent = filename || (lang === "html" ? "index.html" : lang === "css" ? "style.css" : "main.js");
    this.ta.setAttribute("aria-label", label);
    this.ta.readOnly = readOnly;
    const help = document.createElement("p"); help.className = "editor-help"; help.id = id + "-help";
    help.textContent = readOnly ? "Read-only code." : "Tab indents. Press Esc, then Tab, to leave the editor." + (onRun ? " Ctrl+Enter (⌘+Enter) runs the code." : "");
    host.after(help); this.helpEl = help;
    tools.forEach((t) => this.addTool(t.label, t.onClick, t.title));
    this.escaped = false;
    this.ta.addEventListener("input", () => { this.render(); this.onChange && this.onChange(this.value); });
    this.ta.addEventListener("keydown", (e) => this.key(e));
    this.ta.addEventListener("blur", () => { this.escaped = false; });
    this.value = value;
  }
  addTool(label, onClick, title) { const b = document.createElement("button"); b.type = "button"; b.textContent = label; if (title) b.title = title; b.addEventListener("click", onClick); this.head.appendChild(b); return b; }
  get value() { return this.ta.value; }
  set value(v) { this.ta.value = v; this.render(); }
  focus() { this.ta.focus(); }
  mark(kind, line) { this.marks = {}; if (line) this.marks[line] = kind; this.render(); }
  render() {
    const v = this.ta.value;
    const lines = v.split("\n");
    let html = highlight(v, this.lang);
    if (Object.keys(this.marks).length) {
      const hl = html.split("\n");
      for (const [ln, kind] of Object.entries(this.marks)) { const i = Number(ln) - 1; if (hl[i] !== undefined) hl[i] = '<span class="' + (kind === "error" ? "err-line" : "hl-line") + '">' + (hl[i] || " ") + "</span>"; }
      html = hl.join("\n");
    }
    this.pre.innerHTML = html + "\n";
    this.gutter.textContent = lines.map((_, i) => i + 1).join("\n");
  }
  key(e) {
    const ta = this.ta;
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); this.onRun && this.onRun(); return; }
    if (e.key === "Escape") { this.escaped = true; return; }
    if (ta.readOnly) return;
    if (e.key === "Tab" && !this.escaped) {
      e.preventDefault();
      const s = ta.selectionStart, en = ta.selectionEnd, v = ta.value;
      if (e.shiftKey) {
        const ls = v.lastIndexOf("\n", s - 1) + 1;
        if (v.slice(ls, ls + 2) === "  ") { ta.value = v.slice(0, ls) + v.slice(ls + 2); ta.selectionStart = ta.selectionEnd = Math.max(ls, s - 2); }
      } else { ta.value = v.slice(0, s) + "  " + v.slice(en); ta.selectionStart = ta.selectionEnd = s + 2; }
      this.render(); this.onChange && this.onChange(this.value); return;
    }
    if (e.key === "Enter" && !e.shiftKey && !e.altKey) {
      const s = ta.selectionStart, v = ta.value; const ls = v.lastIndexOf("\n", s - 1) + 1;
      const indent = (/^[ \t]*/.exec(v.slice(ls, s)) || [""])[0] + (/[{[(]\s*$/.test(v.slice(ls, s)) ? "  " : "");
      e.preventDefault();
      ta.setRangeText("\n" + indent, s, ta.selectionEnd, "end");
      this.render(); this.onChange && this.onChange(this.value);
    }
  }
}
