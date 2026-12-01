const saved = localStorage.getItem("theme") ?? "light";
let theme = saved;
document.body.dataset.theme = theme;
document.querySelector("#toggle").addEventListener("click", () => {
  theme = theme === "light" ? "dark" : "light";
  localStorage.setItem("theme", theme);
  document.body.dataset.theme = theme;
});
console.log("start:", theme);
document.querySelector("#toggle").click();
console.log("stored:", localStorage.getItem("theme"), document.body.dataset.theme);
