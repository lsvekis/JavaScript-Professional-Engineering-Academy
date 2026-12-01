const btn = document.querySelector("#toggle");
const panel = document.querySelector("#faq");
function setOpen(open) {
  btn.setAttribute("aria-expanded", String(open));
  panel.hidden = !open;
  btn.textContent = open ? "Hide answer" : "Show answer";
}
setOpen(true);
console.log(btn.getAttribute("aria-expanded"), panel.hidden, btn.textContent);
