function createStepper(root) {
  const min = Number(root.dataset.min);
  const max = Number(root.dataset.max);
  const output = root.querySelector("output");
  let value = min;
  root.addEventListener("click", (event) => {
    const button = event.target.closest("[data-step]");
    if (!button) return;
    value = Math.min(max, Math.max(min, value + Number(button.dataset.step)));
    output.textContent = value;
  });
  return { get value() { return value; } };
}
const stepper = createStepper(document.querySelector(".stepper"));
const plus = document.querySelector('[data-step="1"]');
for (let i = 0; i < 4; i++) plus.click();
console.log(stepper.value);
