function SelectableList(items, { onSelect }) {
  const ul = document.createElement("ul");
  for (const item of items) {
    const li = document.createElement("li");
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = item.label;
    button.addEventListener("click", () => onSelect(item));
    li.append(button);
    ul.append(li);
  }
  return ul;
}
const list = SelectableList([{ id: "s", label: "Small" }, { id: "l", label: "Large" }], {
  onSelect: (item) => { document.querySelector("#chosen").textContent = "Chosen: " + item.id; }
});
document.querySelector("#list").replaceWith(list);
list.querySelectorAll("button")[1].click();
console.log(document.querySelector("#chosen").textContent);
