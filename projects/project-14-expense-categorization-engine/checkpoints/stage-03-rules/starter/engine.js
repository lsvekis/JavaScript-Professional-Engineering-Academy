// engine.js · categorisation logic. Pure functions that never change their inputs.

// The category for a description.
function categorize(description, rules) {
  const text = description.toLowerCase();
  const rule = rules.find((r) => text.includes(r.keyword.toLowerCase()));
  return rule ? rule.category : "Uncategorised";
}

// Copies of the transactions, each with a category.
function categorizeAll(transactions, rules) {
  return transactions.map((t) => ({ ...t, category: categorize(t.description, rules) }));
}

// Total amount per category.
function totalsByCategory(categorized) {
  const totals = categorized.reduce((acc, t) => {
    acc[t.category] = (acc[t.category] ?? 0) + t.amount;
    return acc;
  }, {});
  for (const k of Object.keys(totals)) totals[k] = Math.round(totals[k] * 100) / 100;
  return totals;
}

// Total amount per month: { "2026-09": 223.24, ... }.
function monthlyTotals(transactions) {
  const totals = {};
  for (const { date, amount } of transactions) {
    const month = date.slice(0, 7);
    totals[month] = Math.round(((totals[month] ?? 0) + amount) * 100) / 100;
  }
  return totals;
}

// The n biggest categories as [{ category, total }].
function topCategories(totals, n) {
  return Object.entries(totals)
    .sort((a, b) => b[1] - a[1])
    .slice(0, n)
    .map(([category, total]) => ({ category, total }));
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
