// engine.js · categorisation logic. Pure functions that never change their inputs.

// The category for a description.
function categorize(description, rules) {
  // TODO (stage 1): find the first rule whose keyword is in the description (lower case both); return its category or "Uncategorised"
  return "Uncategorised";
}

// Copies of the transactions, each with a category.
function categorizeAll(transactions, rules) {
  // TODO (stage 1): map each transaction to a copy with a category property (use spread)
  return transactions.map((t) => ({ ...t, category: "Uncategorised" }));
}

// Total amount per category.
function totalsByCategory(categorized) {
  // TODO (stage 2): reduce into { Groceries: 105.5, ... }, rounding each total to cents
  return {};
}

// Total amount per month: { "2026-09": 223.24, ... }.
function monthlyTotals(transactions) {
  // TODO (stage 2): group by the first 7 characters of the date (YYYY-MM) and total, rounded to cents
  return {};
}

// The n biggest categories as [{ category, total }].
function topCategories(totals, n) {
  // TODO (stage 2): Object.entries, sort by amount descending, take n, return [{ category, total }]
  return [];
}

// Transactions no rule matched.
function uncategorized(categorized) {
  // TODO (stage 3): keep categorised transactions whose category is Uncategorised
  return [];
}

// Adds a rule. Returns { ok: true, rules } with a new array, or { ok: false, error }.
function addRule(rules, keyword, category) {
  // TODO (stage 3): trim both; return { ok: false, error } for empty values or a keyword already used (ignoring capitals); otherwise { ok: true, rules: new array }
  return { ok: false, error: "Not written yet." };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { categorize, categorizeAll, totalsByCategory, monthlyTotals, topCategories, uncategorized, addRule };
}
