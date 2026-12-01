const defaults = { selected: false };
function Chip(label, options = defaults) {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = label;
  button.addEventListener("click", () => {
    options.selected = !options.selected;
    button.setAttribute("aria-pressed", String(options.selected));
  });
  button.isSelected = () => options.selected;
  return button;
}
const a = Chip("Red");
const b = Chip("Blue");
document.getElementById("chips").append(a, b);
a.click();
console.log(a.isSelected(), b.isSelected());
