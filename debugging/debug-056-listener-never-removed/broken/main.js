let score = 0;
document.addEventListener("keydown", (e) => {
  if (e.key === " ") score++;
});
document.querySelector("#pause").addEventListener("click", () => {
  document.removeEventListener("keydown", (e) => {
    if (e.key === " ") score++;
  });
});
document.dispatchEvent(new KeyboardEvent("keydown", { key: " " }));
document.querySelector("#pause").click();
document.dispatchEvent(new KeyboardEvent("keydown", { key: " " }));
console.log("Score: " + score);
