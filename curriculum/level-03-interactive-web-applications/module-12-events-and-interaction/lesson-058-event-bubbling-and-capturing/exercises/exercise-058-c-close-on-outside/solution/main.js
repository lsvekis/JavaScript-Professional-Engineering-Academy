let closed = false;
const overlay = document.getElementById("overlay");
overlay.addEventListener("click", (event) => {
  if (event.target === event.currentTarget) closed = true;
});
document.getElementById("inside").click();
console.log(closed);
overlay.click();
console.log(closed);
