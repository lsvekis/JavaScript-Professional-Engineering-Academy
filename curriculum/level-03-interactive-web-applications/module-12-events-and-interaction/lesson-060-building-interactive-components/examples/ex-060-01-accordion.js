const accordion = document.querySelector(".accordion");
accordion.addEventListener("click", (event) => {
  const button = event.target.closest("button[aria-controls]");
  if (!button) return;
  const panel = document.getElementById(button.getAttribute("aria-controls"));
  const open = button.getAttribute("aria-expanded") === "true";
  button.setAttribute("aria-expanded", String(!open));
  panel.hidden = open;
});
const [shipping, returns] = accordion.querySelectorAll("button");
returns.click();
console.log(returns.getAttribute("aria-expanded"), document.getElementById("p2").hidden);
returns.click();
console.log(returns.getAttribute("aria-expanded"), document.getElementById("p2").hidden);
