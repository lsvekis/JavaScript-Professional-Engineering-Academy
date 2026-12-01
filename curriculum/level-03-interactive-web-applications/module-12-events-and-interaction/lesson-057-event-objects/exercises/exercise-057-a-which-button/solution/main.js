const buttons = document.querySelectorAll(".size");
let chosen = "";
for (const button of buttons) {
  button.addEventListener("click", (event) => {
    chosen = event.currentTarget.dataset.size;
  });
}
buttons[2].click();
console.log("Size:", chosen);
