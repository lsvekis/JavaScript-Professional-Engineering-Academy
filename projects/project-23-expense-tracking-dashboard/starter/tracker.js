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
  // TODO (stage 1): sum of amounts rounded to cents
  return 0;
}

// One bar per budget category.
function categoryBars(expenses, budgets) {
  // TODO (stage 1): for each category in BUDGETS: { category, total, percent of the largest total (whole number), budget, over }
  return [];
}

// Problems with form input. An empty object means it is valid.
function validateExpense({ description, amount, category, date }, budgets) {
  // TODO (stage 2): errors object: description required; amount a number above 0; category one of the budget names; date in YYYY-MM-DD form
  return {};
}

// Warnings for categories over budget.
function budgetWarnings(bars) {
  // TODO (stage 3): messages for categories over budget: "Fun is $10.00 over its $40 budget."
  return [];
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { BUDGETS, SAMPLE_EXPENSES, totalOf, categoryBars, validateExpense, budgetWarnings };
}
