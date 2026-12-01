function TodoItem(todo, { onToggle }) {
  const li = document.createElement("li");
  const box = document.createElement("input");
  box.type = "checkbox";
  box.checked = todo.done;
  box.addEventListener("change", () => onToggle(todo.id));
  li.append(box, " " + todo.text);
  return li;
}
function TodoList(todos, props) {
  const ul = document.createElement("ul");
  ul.append(...todos.map((t) => TodoItem(t, props)));
  return ul;
}
const state = [{ id: 1, text: "Read", done: false }, { id: 2, text: "Cook", done: false }];
function onToggle(id) {
  const todo = state.find((t) => t.id === id);
  todo.done = !todo.done;
  render();
}
function render() {
  document.querySelector("#app").replaceChildren(TodoList(state, { onToggle }));
}
render();
document.querySelectorAll("#app input")[1].click();
console.log(state.map((t) => t.done).join(","));
