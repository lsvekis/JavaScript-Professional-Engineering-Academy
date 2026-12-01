const state = { todos: [], nextId: 1 };
function addTodo(text) {
  // TODO: push { id, text, done: false } and increase nextId
}
function toggleTodo(id) {
  // TODO: flip done for the todo with this id
}
addTodo("Read");
addTodo("Run");
toggleTodo(2);
console.log(JSON.stringify(state.todos));
