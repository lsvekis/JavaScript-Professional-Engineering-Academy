function Chip(label, { selected = false } = {}) {
  let isOn = selected;
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = label;
  button.addEventListener("click", () => {
    isOn = !isOn;
    button.setAttribute("aria-pressed", String(isOn));
  });
  button.isSelected = () => isOn;
  return button;
}
const a = Chip("Red");
const b = Chip("Blue");
document.getElementById("chips").append(a, b);
a.click();
console.log(a.isSelected(), b.isSelected());
