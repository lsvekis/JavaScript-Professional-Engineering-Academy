const button = document.querySelector("#more");
const details = document.querySelector("#details");
let open = false;
function render() {
  // TODO: details.hidden, aria-expanded and the button text
  // ("Show details" or "Hide details") must all follow open
}
button.addEventListener("click", () => {
  open = !open;
  render();
});
button.click();
console.log(details.hidden, button.getAttribute("aria-expanded"), button.textContent);
