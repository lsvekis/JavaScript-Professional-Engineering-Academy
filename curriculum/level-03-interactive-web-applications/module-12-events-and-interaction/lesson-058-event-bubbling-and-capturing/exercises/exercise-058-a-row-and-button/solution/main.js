const actions = [];
document.getElementById("row").addEventListener("click", () => actions.push("open"));
document.getElementById("archive").addEventListener("click", (event) => {
  event.stopPropagation();
  actions.push("archive");
});
document.getElementById("archive").click();
console.log(actions.join(", "));
