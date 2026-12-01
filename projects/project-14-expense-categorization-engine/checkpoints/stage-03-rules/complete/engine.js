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
  return categorized.filter((t) => t.category === "Uncategorised");
}

// Adds a rule. Returns { ok: true, rules } with a new array, or { ok: false, error }.
function addRule(rules, keyword, category) {
  const k = keyword.trim().toLowerCase(), c = category.trim();
  if (k === "" || c === "") return { ok: false, error: "Enter a keyword and a category." };
  const used = new Set(rules.map((r) => r.keyword.toLowerCase()));
  if (used.has(k)) return { ok: false, error: "There is already a rule for " + k + "." };
  return { ok: true, rules: [...rules, { keyword: k, category: c }] };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { categorize, categorizeAll, totalsByCategory, monthlyTotals, topCategories, uncategorized, addRule };
}
