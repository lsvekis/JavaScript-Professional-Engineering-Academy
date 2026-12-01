function createSwitch(input) {
  input.addEventListener("change", () => {
    input.dispatchEvent(new CustomEvent("toggle", { detail: { on: input.checked }, bubbles: true }));
  });
}
createSwitch(document.querySelector("#dark"));
document.addEventListener("toggle", (event) => {
  document.querySelector("#status").textContent = event.detail.on ? "Dark" : "Light";
  console.log("toggle", event.detail.on);
});
document.querySelector("#dark").click();
console.log(document.querySelector("#status").textContent);
