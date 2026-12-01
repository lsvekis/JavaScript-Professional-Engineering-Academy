// tracker.js · expense state. Pure functions for validation and totals.

// Monthly budgets and sample expenses (fictional).
const BUDGETS = { Groceries: 200, Transport: 100, Fun: 40, Bills: 150 };
const SAMPLE_EXPENSES = [
  { id: 1, date: "2026-11-02", description: "Market", amount: 64.5, category: "Groceries" },
  { id: 2, date: "2026-11-05", description: "Bus pass", amount: 45, category: "Transport" },
  { id: 3, date: "2026-11-12", description: "Supermarket", amount: 48, category: "Groceries" },
  { id: 4, date: "2026-11-20", description: "Internet", amount: 30, category: "Bills" },
];

// Total of the expenses.
function totalOf(expenses) {
  return Math.round(expenses.reduce((s, e) => s + e.amount, 0) * 100) / 100;
}

// One bar per budget category.
function categoryBars(expenses, budgets) {
  const totals = Object.keys(budgets).map((category) => ({ category, total: totalOf(expenses.filter((e) => e.category === category)) }));
  const max = Math.max(1, ...totals.map((t) => t.total));
  return totals.map((t) => ({ ...t, percent: Math.round(t.total / max * 100), budget: budgets[t.category], over: t.total > budgets[t.category] }));
}

// Problems with form input. An empty object means it is valid.
function validateExpense({ description, amount, category, date }, budgets) {
  const errors = {};
  if (description.trim() === "") errors.description = "Enter a description.";
  if (!(Number(amount) > 0)) errors.amount = "Enter an amount above 0.";
  if (!(category in budgets)) errors.category = "Choose a category.";
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) errors.date = "Choose a date.";
  return errors;
}

// Warnings for categories over budget.
function budgetWarnings(bars) {
  return bars.filter((b) => b.over).map((b) => b.category + " is $" + (b.total - b.budget).toFixed(2) + " over its $" + b.budget + " budget.");
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { BUDGETS, SAMPLE_EXPENSES, totalOf, categoryBars, validateExpense, budgetWarnings };
}
