function saveTodos(todos) {
  // TODO
}
function loadTodos() {
  // TODO: return the saved array, or [] if nothing is saved
}
console.log(loadTodos().length);
saveTodos([{ text: "Read", done: false }, { text: "Run", done: true }]);
const todos = loadTodos();
console.log(todos.length, todos[1].done);
