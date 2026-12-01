const tip = document.querySelector("#tip");
function showTip() {
  console.log("Tip: press / to search");
}
tip.addEventListener("click", showTip);
tip.click();
tip.removeEventListener("click", showTip);
tip.click();
console.log("done");
