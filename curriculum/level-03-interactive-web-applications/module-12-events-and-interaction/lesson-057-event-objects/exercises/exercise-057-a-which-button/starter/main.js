const buttons = document.querySelectorAll(".size");
let chosen = "";
for (const button of buttons) {
  button.addEventListener("click", () => {
    chosen = buttons[0].dataset.size;
  });
}
buttons[2].click();
console.log("Size:", chosen);
