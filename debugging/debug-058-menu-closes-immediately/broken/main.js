const menu = document.getElementById("menu");
document.getElementById("open").addEventListener("click", () => {
  menu.hidden = false;
});
document.addEventListener("click", () => {
  menu.hidden = true;
});
document.getElementById("open").click();
console.log("menu open: " + !menu.hidden);
