const button = document.getElementById("toggle");
const panel = document.getElementById(button.getAttribute("aria-controls"));
button.addEventListener("click", () => {
  const open = button.getAttribute("aria-expanded") === "true";
  button.setAttribute("aria-expanded", String(!open));
  panel.hidden = open;
});
button.click();
console.log(button.getAttribute("aria-expanded"), panel.hidden);
button.click();
console.log(button.getAttribute("aria-expanded"), panel.hidden);
