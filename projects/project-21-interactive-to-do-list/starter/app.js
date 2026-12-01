// app.js · renders the state and handles events. You write this file in Level 3.

const STORAGE_KEY = "jspa-todos";
const form = document.querySelector("#todo-form");
const input = document.querySelector("#todo-text");
const listEl = document.querySelector("#todo-list");
const countEl = document.querySelector("#count");
let filter = "all";

// Draws the list from state. Uses filterTodos so the current filter applies.
function render() {
  // TODO (stage 1): clear the list, create one <li> per task (checkbox, text, delete button with data-id), and update the count text
}

// Connects the form and the list. update() saves and redraws.
function bindEvents() {
  // TODO (stage 2): listen for submit (preventDefault, addTodo, clear the input, update) and for change/click on the list (one delegated listener each)
}

// Connects the filter buttons.
function bindFilters() {
  // TODO (stage 3): one listener on each filter button: set filter, update every button's aria-pressed, render
}

// Saves the tasks.
function saveTodos(list) {
  // TODO (stage 3): localStorage.setItem(STORAGE_KEY, JSON.stringify(list))
}

// Loads the tasks, or the samples on a first visit or when the saved data is broken.
function loadTodos() {
  // TODO (stage 3): read STORAGE_KEY; parse it inside try/catch; return SAMPLE_TODOS when it is missing, broken or not an array
  return SAMPLE_TODOS;
}

function update() {
  saveTodos(todos);
  render();
}

let todos = loadTodos();
render();
bindEvents();
bindFilters();
