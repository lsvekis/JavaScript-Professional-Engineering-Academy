const tasks = ["Pay rent", "Buy milk"];
const list = document.querySelector("#tasks");
function render() {
  for (const t of tasks) {
    const li = document.createElement("li");
    li.textContent = t;
    list.append(li);
  }
}
render();
tasks.push("Call Sam");
render();
console.log("Items shown: " + list.children.length);
