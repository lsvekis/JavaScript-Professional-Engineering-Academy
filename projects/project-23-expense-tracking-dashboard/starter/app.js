// app.js · renders the table and the dashboard and handles the form. You write this file.

const STORAGE_KEY = "jspa-expenses";
const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toFixed(2);

// Draws the expense table.
function renderTable() {
  // TODO (stage 1): rows newest date first (sort a copy); each row has the four values (amount formatted) and a Delete button with data-id
}

// Draws the dashboard.
function renderDashboard() {
  // TODO (stage 1): show the total; one <li> per category bar (name, a div.bar with width = percent%, amount); add class over when over budget; list the warnings
}

// Connects the form.
function bindForm() {
  // TODO (stage 2): submit: read the fields, validate; show or clear each error and aria-invalid; focus the first invalid field; otherwise add the expense, reset, announce and update
}

// Connects the delete buttons (delegation).
function bindTable() {
  // TODO (stage 3): one click listener on the table body removes the expense with the button's data-id
}

// Saves the expenses.
function saveExpenses(list) {
  // TODO (stage 3): save with JSON.stringify
}

// Loads the expenses or the samples.
function loadExpenses() {
  // TODO (stage 3): parse safely, fall back to SAMPLE_EXPENSES
  return SAMPLE_EXPENSES;
}

function update() {
  saveExpenses(expenses);
  renderTable();
  renderDashboard();
}

let expenses = loadExpenses();
renderTable();
renderDashboard();
bindForm();
bindTable();
