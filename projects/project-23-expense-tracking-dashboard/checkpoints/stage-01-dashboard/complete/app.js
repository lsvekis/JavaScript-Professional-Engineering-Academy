// app.js · renders the table and the dashboard and handles the form. You write this file.

const STORAGE_KEY = "jspa-expenses";
const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toFixed(2);

// Draws the expense table.
function renderTable() {
  $("rows").innerHTML = "";
  for (const e of [...expenses].sort((a, b) => b.date.localeCompare(a.date))) {
    const tr = document.createElement("tr");
    for (const v of [e.date, e.description, e.category, money(e.amount)]) {
      const td = document.createElement("td");
      td.textContent = v;
      tr.append(td);
    }
    tr.lastChild.className = "num";
    const td = document.createElement("td");
    const b = document.createElement("button");
    b.type = "button"; b.className = "secondary"; b.textContent = "Delete";
    b.dataset.id = e.id;
    b.setAttribute("aria-label", "Delete " + e.description);
    td.append(b);
    tr.append(td);
    $("rows").append(tr);
  }
}

// Draws the dashboard.
function renderDashboard() {
  $("total").textContent = money(totalOf(expenses)) + " spent";
  const bars = categoryBars(expenses, BUDGETS);
  $("bars").innerHTML = "";
  for (const b of bars) {
    const li = document.createElement("li");
    li.classList.toggle("over", b.over);
    const name = document.createElement("span"); name.textContent = b.category;
    const bar = document.createElement("div"); bar.className = "bar"; bar.style.width = b.percent + "%";
    const amount = document.createElement("span"); amount.textContent = money(b.total); amount.className = "num";
    li.append(name, bar, amount);
    $("bars").append(li);
  }
  $("warnings").innerHTML = "";
  for (const w of budgetWarnings(bars)) { const li = document.createElement("li"); li.textContent = w; $("warnings").append(li); }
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
