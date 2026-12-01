const state = { value: 0 };
function update(action) {
  if (action === "inc") state.value++;
  else if (action === "dec") state.value--;
  else if (action === "reset") state.value = 0;
}
function render() {
  document.querySelector("#value").textContent = state.value;
  document.querySelector("#note").textContent = state.value < 0 ? "Negative!" : "";
}
document.querySelector("#app").addEventListener("click", (event) => {
  const action = event.target.closest("[data-action]")?.dataset.action;
  if (!action) return;
  update(action);
  render();
});
render();
const click = (a) => document.querySelector(`[data-action="${a}"]`).click();
["inc", "inc", "dec", "dec", "dec"].forEach(click);
console.log(document.querySelector("#value").textContent, document.querySelector("#note").textContent);
