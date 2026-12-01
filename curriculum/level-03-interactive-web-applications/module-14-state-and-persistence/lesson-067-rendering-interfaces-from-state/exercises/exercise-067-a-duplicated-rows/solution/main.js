const state = { names: ["Ada", "Lin"] };
const list = document.querySelector("#list");
function render() {
  list.replaceChildren(...state.names.map((name) => {
    const li = document.createElement("li");
    li.textContent = name;
    return li;
  }));
}
render();
state.names.push("Sam");
render();
console.log(list.children.length);
