function Pager({ page, pages, onChange }) {
  const nav = document.createElement("div");
  const button = (label, target, disabled) => {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = label;
    b.disabled = disabled;
    if (label === String(page)) b.setAttribute("aria-current", "page");
    b.addEventListener("click", () => onChange(target));
    return b;
  };
  nav.append(button("Prev", page - 1, page === 1));
  for (let p = 1; p <= pages; p++) nav.append(button(String(p), p, false));
  nav.append(button("Next", page + 1, page === pages));
  return nav;
}
let page = 1;
function render() {
  document.querySelector("#pager").replaceChildren(Pager({ page, pages: 3, onChange: (p) => { page = p; render(); } }));
}
render();
const next = () => [...document.querySelectorAll("#pager button")].find((b) => b.textContent === "Next");
next().click();
next().click();
console.log(page, next().disabled, document.querySelector('[aria-current="page"]').textContent);
