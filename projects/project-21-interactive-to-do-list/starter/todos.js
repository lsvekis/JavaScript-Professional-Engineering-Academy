// todos.js · to-do state. Pure functions: each one returns a new list and never touches the page.

// Sample tasks shown on the first visit (fictional).
const SAMPLE_TODOS = [
  { id: 1, text: "Water the plants", done: false },
  { id: 2, text: "Read chapter 4", done: true },
  { id: 3, text: "Email the landlord", done: false },
];

// Adds a task. Returns a new array (the same array when the text is empty).
function addTodo(list, text) {
  // TODO (stage 1): trim the text; if it is empty return the same list; otherwise a new list with { id: highest id + 1, text, done: false }
  return list;
}

// Flips done for one task.
function toggleTodo(list, id) {
  // TODO (stage 1): map to a copy where the matching task has done flipped
  return list;
}

// Removes one task.
function removeTodo(list, id) {
  // TODO (stage 1): filter out the task with this id
  return list;
}

// Number of tasks still to do.
function remainingCount(list) {
  // TODO (stage 1): how many tasks are not done
  return 0;
}

// Tasks for a filter: "all", "active" or "done".
function filterTodos(list, filter) {
  // TODO (stage 3): "active" keeps tasks not done, "done" keeps done tasks, anything else keeps all
  return list;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SAMPLE_TODOS, addTodo, toggleTodo, removeTodo, remainingCount, filterTodos };
}
