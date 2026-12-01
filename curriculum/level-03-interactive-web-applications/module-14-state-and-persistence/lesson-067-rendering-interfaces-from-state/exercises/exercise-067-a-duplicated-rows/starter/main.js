const state = { names: ["Ada", "Lin"] };
const list = document.querySelector("#list");
function render() {
  for (const name of state.names) {
    const li = document.createElement("li");
    li.textContent = name;
    list.append(li);
  }
}
render();
state.names.push("Sam");
render();
console.log(list.children.length);
