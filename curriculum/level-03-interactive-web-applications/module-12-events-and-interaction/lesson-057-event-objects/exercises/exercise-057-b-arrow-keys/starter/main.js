let x = 0;
document.addEventListener("keydown", (event) => {
  // TODO: ArrowRight adds 1, ArrowLeft subtracts 1, other keys do nothing
  document.querySelector("#pos").textContent = x;
});
for (const key of ["ArrowRight", "ArrowRight", "a", "ArrowLeft", "ArrowRight"]) {
  document.dispatchEvent(new KeyboardEvent("keydown", { key }));
}
console.log("x =", x);
