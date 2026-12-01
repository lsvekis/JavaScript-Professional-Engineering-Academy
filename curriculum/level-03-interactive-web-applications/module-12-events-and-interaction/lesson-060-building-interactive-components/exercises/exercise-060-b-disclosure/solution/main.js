const button = document.querySelector("#more");
const details = document.querySelector("#details");
let open = false;
function render() {
  details.hidden = !open;
  button.setAttribute("aria-expanded", String(open));
  button.textContent = open ? "Hide details" : "Show details";
}
button.addEventListener("click", () => {
  open = !open;
  render();
});
button.click();
console.log(details.hidden, button.getAttribute("aria-expanded"), button.textContent);
