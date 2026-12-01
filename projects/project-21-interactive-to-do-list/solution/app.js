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
  const buttons = document.querySelectorAll("[data-filter]");
  for (const b of buttons) {
    b.addEventListener("click", () => {
      filter = b.dataset.filter;
      for (const other of buttons) other.setAttribute("aria-pressed", String(other === b));
      render();
    });
  }
}

// Saves the tasks.
function saveTodos(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}

// Loads the tasks, or the samples on a first visit or when the saved data is broken.
function loadTodos() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return Array.isArray(saved) ? saved : SAMPLE_TODOS;
  } catch (e) {
    return SAMPLE_TODOS;
  }
}

function update() {
  saveTodos(todos);
  render();
}

let todos = loadTodos();
render();
bindEvents();
bindFilters();
