const tasks = ["Pay rent", "Buy milk"];
const list = document.querySelector("#tasks");
function render() {
  const items = tasks.map((t) => {
    const li = document.createElement("li");
    li.textContent = t;
    return li;
  });
  list.replaceChildren(...items);
}
render();
tasks.push("Call Sam");
render();
console.log("Items shown: " + list.children.length);
