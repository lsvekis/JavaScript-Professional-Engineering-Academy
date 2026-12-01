// Learning object 052: Pagination explorer. Change the number of items, the page size and the page, and see the
// page count, the slice bounds and which items are shown. Pure calculation; nothing is executed.
import { h, announce, grid } from "./kit.js";

export function mount(host, cfg) {
  host.innerHTML = "";
  const st = { total: cfg.total || 23, size: cfg.size || 5, page: 1 };
  const num = (label, key, min) => {
    const id = "pg-" + key + Math.random().toString(36).slice(2, 6);
    const input = h("input", { id, type: "number", min: String(min), value: String(st[key]), class: "mono" });
    input.addEventListener("input", () => { const n = Math.floor(Number(input.value)); if (Number.isFinite(n) && n >= min) { st[key] = n; if (key !== "page") st.page = 1; draw(); } });
    return { input, el: h("div", { class: "field" }, h("label", { for: id }, label), input) };
  };
  const total = num("Total items", "total", 0), size = num("Page size", "size", 1), page = num("Page (from 1)", "page", 1);
  const prev = h("button", { type: "button", onclick: () => { st.page--; draw(); } }, "Prev"), next = h("button", { type: "button", onclick: () => { st.page++; draw(); } }, "Next");
  const pager = h("div", { class: "chips", role: "group", "aria-label": "Pages" });
  const fb = h("p", { class: "feedback ok", "aria-live": "polite" }), out = h("div");
  host.append(h("div", { class: "grid-3" }, total.el, size.el, page.el), h("div", { class: "runbar" }, prev, next), pager, fb, out);
  function draw() {
    const pages = Math.max(1, Math.ceil(st.total / st.size));
    const asked = st.page;
    st.page = Math.min(Math.max(1, st.page), pages);
    page.input.value = String(st.page); total.input.value = String(st.total); size.input.value = String(st.size);
    const start = (st.page - 1) * st.size, end = Math.min(st.page * st.size, st.total);
    prev.disabled = st.page === 1; next.disabled = st.page === pages;
    pager.innerHTML = "";
    for (let p = 1; p <= pages && p <= 30; p++) {
      const b = h("button", { type: "button", class: "chip", "aria-current": p === st.page ? "page" : null }, String(p));
      if (p === st.page) b.setAttribute("aria-pressed", "true");
      b.addEventListener("click", () => { st.page = p; draw(); });
      pager.append(b);
    }
    out.innerHTML = "";
    out.append(grid(["Calculation", "Value"], [["pages = Math.ceil(" + st.total + " / " + st.size + ")", String(pages)], ["start = (" + st.page + " - 1) * " + st.size, String(start)], ["end = " + st.page + " * " + st.size, String(st.page * st.size)], ["items.slice(" + start + ", " + st.page * st.size + ")", st.total ? "Item " + (start + 1) + " to Item " + end + " (" + (end - start) + " items)" : "[] (no items)"]]));
    fb.textContent = (asked !== st.page ? "Page " + asked + " does not exist, so it was clamped to " + st.page + ". " : "") + "Page " + st.page + " of " + pages + (st.total ? ": showing items " + (start + 1) + "–" + end + " of " + st.total + "." : ": nothing to show.") + (st.page === pages && st.total % st.size ? " The last page is partial." : "");
    announce(fb.textContent);
  }
  draw();
}
