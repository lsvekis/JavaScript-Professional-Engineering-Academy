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
  $("expense-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const input = { description: $("description").value, amount: $("amount").value, category: $("category").value, date: $("date").value };
    const errors = validateExpense(input, BUDGETS);
    let first = null;
    for (const name of ["description", "amount", "category"]) {
      $(name + "-error").textContent = errors[name] || "";
      $(name).setAttribute("aria-invalid", String(!!errors[name]));
      if (errors[name] && !first) first = $(name);
    }
    if (first) { first.focus(); $("form-status").textContent = Object.keys(errors).length + " problem(s) to fix."; return; }
    const id = expenses.reduce((m, e) => Math.max(m, e.id), 0) + 1;
    expenses = [...expenses, { id, date: input.date, description: input.description.trim(), amount: Math.round(Number(input.amount) * 100) / 100, category: input.category }];
    $("description").value = ""; $("amount").value = ""; $("category").value = "";
    $("form-status").textContent = "Expense added.";
    update();
  });
}

// Connects the delete buttons (delegation).
function bindTable() {
  $("rows").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-id]");
    if (!b) return;
    expenses = expenses.filter((e) => e.id !== Number(b.dataset.id));
    update();
  });
}

// Saves the expenses.
function saveExpenses(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}

// Loads the expenses or the samples.
function loadExpenses() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return Array.isArray(saved) ? saved : SAMPLE_EXPENSES;
  } catch (e) {
    return SAMPLE_EXPENSES;
  }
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
