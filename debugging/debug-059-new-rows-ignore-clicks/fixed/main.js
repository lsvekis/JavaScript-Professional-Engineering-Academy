const list = document.getElementById("list");
let selected = "none";
list.addEventListener("click", (event) => {
  const li = event.target.closest("li");
  if (li) selected = li.textContent;
});
document.getElementById("add").addEventListener("click", () => {
  const li = document.createElement("li");
  li.textContent = "Row " + (list.children.length + 1);
  list.append(li);
});
document.getElementById("add").click();
list.lastElementChild.click();
console.log("selected: " + selected);
