let score = 0;
function onKey(e) {
  if (e.key === " ") score++;
}
document.addEventListener("keydown", onKey);
document.querySelector("#pause").addEventListener("click", () => {
  document.removeEventListener("keydown", onKey);
});
document.dispatchEvent(new KeyboardEvent("keydown", { key: " " }));
document.querySelector("#pause").click();
document.dispatchEvent(new KeyboardEvent("keydown", { key: " " }));
console.log("Score: " + score);
