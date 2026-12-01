function saveTodos(todos) {
  localStorage.setItem("todos", JSON.stringify(todos));
}
function loadTodos() {
  const text = localStorage.getItem("todos");
  return text === null ? [] : JSON.parse(text);
}
console.log(loadTodos().length);
saveTodos([{ text: "Read", done: false }, { text: "Run", done: true }]);
const todos = loadTodos();
console.log(todos.length, todos[1].done);
