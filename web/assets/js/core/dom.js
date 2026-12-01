// Tiny DOM helpers shared by components. h() never parses strings as HTML.
export function h(tag, attrs = {}, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === "class") el.className = v; else if (k === "text") el.textContent = v;
    else if (k.startsWith("on") && typeof v === "function") el.addEventListener(k.slice(2), v);
    else el.setAttribute(k, v === true ? "" : v);
  }
  for (const kid of kids.flat()) if (kid != null && kid !== false) el.append(kid instanceof Node ? kid : document.createTextNode(String(kid)));
  return el;
}
export const $ = (s, r = document) => r.querySelector(s);
export const $$ = (s, r = document) => [...r.querySelectorAll(s)];
export const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
// Inline formatting for trusted academy text: `code` and **bold** only, after escaping.
export const inline = (s) => esc(s).replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
let live = null;
export function announce(text) {
  if (!live) { live = h("div", { class: "sr", "aria-live": "polite", role: "status" }); document.body.appendChild(live); }
  live.textContent = ""; setTimeout(() => (live.textContent = text), 30);
}
let toastBox = null;
export function toast(text, ms = 2600) {
  if (!toastBox) { toastBox = h("div", { class: "live" }); document.body.appendChild(toastBox); }
  const t = h("div", { class: "toast", role: "status" }, text); toastBox.appendChild(t); setTimeout(() => t.remove(), ms);
}
export function download(name, content, type = "text/plain") {
  const blob = content instanceof Blob ? content : new Blob([content], { type: type + ";charset=utf-8" });
  const a = h("a", { href: URL.createObjectURL(blob), download: name }); document.body.appendChild(a); a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
}
export async function copyText(text) {
  try { await navigator.clipboard.writeText(text); toast("Copied to the clipboard"); return true; }
  catch (e) { const ta = h("textarea", { class: "sr" }); ta.value = text; document.body.appendChild(ta); ta.select(); let ok = false; try { ok = document.execCommand("copy"); } catch (x) {} ta.remove(); toast(ok ? "Copied to the clipboard" : "Copy failed: select the code and copy it manually"); return ok; }
}
export function pageData() { const el = document.getElementById("page-data"); return el ? JSON.parse(el.textContent) : {}; }
