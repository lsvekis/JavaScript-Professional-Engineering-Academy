const state = { todos: [], nextId: 1 };
function addTodo(text) {
  state.todos.push({ id: state.nextId++, text, done: false });
}
function toggleTodo(id) {
  const todo = state.todos.find((t) => t.id === id);
  if (todo) todo.done = !todo.done;
}
addTodo("Read");
addTodo("Run");
toggleTodo(2);
console.log(JSON.stringify(state.todos));
