// Small, dependency-free JavaScript/HTML/CSS highlighter for the code editor overlay. Output is escaped.
const KW = new Set("break case catch class const continue debugger default delete do else export extends finally for function if import in instanceof let new return super switch this throw try typeof var void while with yield async await of static get set from as".split(" "));
const LIT = new Set(["true", "false", "null", "undefined", "NaN", "Infinity"]);
export const escapeHtml = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const span = (c, t) => '<span class="' + c + '">' + escapeHtml(t) + "</span>";

export function highlightJS(src) {
  let out = "", i = 0; const n = src.length;
  while (i < n) {
    const c = src[i], d = src[i + 1];
    if (c === "/" && d === "/") { let j = src.indexOf("\n", i); if (j < 0) j = n; out += span("tk-com", src.slice(i, j)); i = j; continue; }
    if (c === "/" && d === "*") { let j = src.indexOf("*/", i + 2); j = j < 0 ? n : j + 2; out += span("tk-com", src.slice(i, j)); i = j; continue; }
    if (c === '"' || c === "'" || c === "`") {
      let j = i + 1;
      while (j < n && src[j] !== c) { if (src[j] === "\\") j++; else if (c !== "`" && src[j] === "\n") break; j++; }
      j = Math.min(n, j + 1); out += span("tk-str", src.slice(i, j)); i = j; continue;
    }
    if (/[0-9]/.test(c) || (c === "." && /[0-9]/.test(d || ""))) { const m = /^(0[xXbBoO][\da-fA-F_]+n?|\d[\d_]*(\.\d*)?([eE][+-]?\d+)?n?|\.\d+([eE][+-]?\d+)?)/.exec(src.slice(i)); const t = m ? m[0] : c; out += span("tk-num", t); i += t.length; continue; }
    if (/[A-Za-z_$]/.test(c)) {
      const m = /^[A-Za-z_$][\w$]*/.exec(src.slice(i))[0];
      const after = src.slice(i + m.length).match(/^\s*\(/);
      if (KW.has(m)) out += span("tk-kw", m); else if (LIT.has(m)) out += span("tk-lit", m); else if (after) out += span("tk-fn", m); else out += escapeHtml(m);
      i += m.length; continue;
    }
    if (/[{}()[\];,.:?=+\-*/%<>!&|^~]/.test(c)) { out += span("tk-pun", c); i++; continue; }
    out += escapeHtml(c); i++;
  }
  return out;
}
export function highlightMarkup(src) {
  return escapeHtml(src).replace(/(&lt;\/?)([a-zA-Z][\w-]*)/g, '$1<span class="tk-kw">$2</span>').replace(/([\w-]+)=(&quot;|")(.*?)\2/g, '<span class="tk-fn">$1</span>=<span class="tk-str">"$3"</span>').replace(/(&lt;!--[\s\S]*?--&gt;)/g, '<span class="tk-com">$1</span>');
}
export function highlightCSS(src) {
  return escapeHtml(src).replace(/(\/\*[\s\S]*?\*\/)/g, '<span class="tk-com">$1</span>').replace(/([\w-]+)(\s*:)/g, '<span class="tk-fn">$1</span>$2').replace(/(#[0-9a-fA-F]{3,8}|\b\d+(\.\d+)?(px|rem|em|%|vh|vw|s|ms)?\b)/g, '<span class="tk-num">$1</span>');
}
export function highlight(src, lang) { return lang === "html" ? highlightMarkup(src) : lang === "css" ? highlightCSS(src) : highlightJS(src); }
