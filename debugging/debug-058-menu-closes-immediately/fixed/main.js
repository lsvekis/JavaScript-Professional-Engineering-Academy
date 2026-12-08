const menu = document.getElementById("menu");
const openButton = document.getElementById("open");
openButton.addEventListener("click", () => {
  menu.hidden = false;
});
document.addEventListener("click", (event) => {
  if (!menu.contains(event.target) && !openButton.contains(event.target)) menu.hidden = true;
});
openButton.click();
console.log("menu open: " + !menu.hidden);
