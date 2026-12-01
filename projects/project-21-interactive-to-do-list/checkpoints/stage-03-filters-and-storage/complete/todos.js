// todos.js · to-do state. Pure functions: each one returns a new list and never touches the page.

// Sample tasks shown on the first visit (fictional).
const SAMPLE_TODOS = [
  { id: 1, text: "Water the plants", done: false },
  { id: 2, text: "Read chapter 4", done: true },
  { id: 3, text: "Email the landlord", done: false },
];

// Adds a task. Returns a new array (the same array when the text is empty).
function addTodo(list, text) {
  const clean = text.trim();
  if (clean === "") return list;
  const id = list.reduce((max, t) => Math.max(max, t.id), 0) + 1;
  return [...list, { id, text: clean, done: false }];
}

// Flips done for one task.
function toggleTodo(list, id) {
  return list.map((t) => (t.id === id ? { ...t, done: !t.done } : t));
}

// Removes one task.
function removeTodo(list, id) {
  return list.filter((t) => t.id !== id);
}

// Number of tasks still to do.
function remainingCount(list) {
  return list.filter((t) => !t.done).length;
}

// Tasks for a filter: "all", "active" or "done".
function filterTodos(list, filter) {
  if (filter === "active") return list.filter((t) => !t.done);
  if (filter === "done") return list.filter((t) => t.done);
  return list;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SAMPLE_TODOS, addTodo, toggleTodo, removeTodo, remainingCount, filterTodos };
}
