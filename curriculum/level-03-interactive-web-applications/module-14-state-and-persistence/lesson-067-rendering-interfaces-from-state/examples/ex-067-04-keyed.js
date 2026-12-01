const rows = document.querySelector("#rows");
const byId = new Map();
function render(items) {
  rows.replaceChildren(...items.map((item) => {
    let li = byId.get(item.id);
    if (!li) {
      li = document.createElement("li");
      byId.set(item.id, li);
    }
    li.textContent = item.name;
    return li;
  }));
}
render([{ id: 1, name: "A" }, { id: 2, name: "B" }]);
const first = rows.firstElementChild;
render([{ id: 2, name: "B" }, { id: 1, name: "A*" }]);
console.log(rows.lastElementChild === first, rows.textContent);
