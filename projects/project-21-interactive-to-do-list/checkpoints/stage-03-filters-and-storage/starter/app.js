// app.js · renders the state and handles events. You write this file in Level 3.

const STORAGE_KEY = "jspa-todos";
const form = document.querySelector("#todo-form");
const input = document.querySelector("#todo-text");
const listEl = document.querySelector("#todo-list");
const countEl = document.querySelector("#count");
let filter = "all";

// Draws the list from state. Uses filterTodos so the current filter applies.
function render() {
  listEl.innerHTML = "";
  for (const todo of filterTodos(todos, filter)) {
    const li = document.createElement("li");
    li.dataset.id = todo.id;
    li.classList.toggle("done", todo.done);
    const label = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.checked = todo.done;
    const span = document.createElement("span");
    span.textContent = todo.text;
    label.append(box, span);
    const del = document.createElement("button");
    del.type = "button";
    del.className = "secondary";
    del.textContent = "Delete";
    del.setAttribute("aria-label", "Delete " + todo.text);
    li.append(label, del);
    listEl.append(li);
  }
  const left = remainingCount(todos);
  countEl.textContent = left + (left === 1 ? " task left" : " tasks left");
}

// Connects the form and the list. update() saves and redraws.
function bindEvents() {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    todos = addTodo(todos, input.value);
    input.value = "";
    update();
  });
  listEl.addEventListener("change", (event) => {
    if (!event.target.matches("input[type=checkbox]")) return;
    todos = toggleTodo(todos, Number(event.target.closest("li").dataset.id));
    update();
  });
  listEl.addEventListener("click", (event) => {
    const del = event.target.closest("button");
    if (!del) return;
    todos = removeTodo(todos, Number(del.closest("li").dataset.id));
    update();
  });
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
