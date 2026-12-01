const state = { todos: [{ t: "Read", done: true }, { t: "Cook", done: false }], showDone: false };
function render() {
  const visible = state.todos.filter((x) => state.showDone || !x.done);
  document.querySelector("#summary").textContent = visible.length ? visible.length + " shown" : "Nothing to show";
  document.querySelector("#list").replaceChildren(...visible.map((x) => Object.assign(document.createElement("li"), { textContent: x.t })));
}
render();
console.log(document.querySelector("#summary").textContent, document.querySelector("#list").textContent);
state.showDone = true;
render();
console.log(document.querySelector("#summary").textContent, document.querySelector("#list").textContent);
