let x = 0;
document.addEventListener("keydown", (event) => {
  if (event.key === "ArrowRight") x++;
  else if (event.key === "ArrowLeft") x--;
  document.querySelector("#pos").textContent = x;
});
for (const key of ["ArrowRight", "ArrowRight", "a", "ArrowLeft", "ArrowRight"]) {
  document.dispatchEvent(new KeyboardEvent("keydown", { key }));
}
console.log("x =", x);
