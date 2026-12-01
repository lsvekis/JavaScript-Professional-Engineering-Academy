// budget.js · budget logic. Pure functions: no page access, so they can be tested.

// Rounds money to cents. Provided.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

// Formats money as $1,234.50. Provided.
function formatMoney(amount) {
  return "$" + amount.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

// Average monthly income from an hourly rate and weekly hours.
function monthlyIncome(hourlyRate, hoursPerWeek) {
  return roundMoney(hourlyRate * hoursPerWeek * 52 / 12);
}

// Total of the four monthly expenses.
function totalExpenses(rent, food, transport, other) {
  return roundMoney(rent + food + transport + other);
}

// What is left after expenses (negative when overspending).
function remaining(income, expenses) {
  return roundMoney(income - expenses);
}

// Budget status from income and expenses.
function budgetStatus(income, expenses) {
  const left = income - expenses;
  if (left < 0) return "Over budget";
  if (left < income * 0.1) return "Tight";
  return "Healthy";
}

// The 50/30/20 rule: the amount for "needs", "wants" or "savings".
function ruleAmount(income, kind) {
  switch (kind) {
    case "needs": return roundMoney(income * 0.5);
    case "wants": return roundMoney(income * 0.3);
    case "savings": return roundMoney(income * 0.2);
    default: return 0;
  }
}

// Percentage of income that is saved, to one decimal place.
function savingsRate(income, saved) {
  if (income <= 0) return 0;
  return Math.round(saved / income * 1000) / 10;
}

// Months of saving needed to reach a goal (-1 when nothing is saved each month).
function monthsToGoal(goal, monthlySaving) {
  if (monthlySaving <= 0) return -1;
  let saved = 0;
  let months = 0;
  while (saved < goal) {
    saved += monthlySaving;
    months++;
  }
  return months;
}

// Checks one amount typed in a field. Returns { ok: true, value } or { ok: false, error }.
function parseAmount(text) {
  const value = Number(text);
  if (text.trim() === "" || !Number.isFinite(value)) return { ok: false, error: "Enter a number." };
  if (value < 0) return { ok: false, error: "Enter an amount of 0 or more." };
  return { ok: true, value };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { roundMoney, formatMoney, monthlyIncome, totalExpenses, remaining, budgetStatus, ruleAmount, savingsRate, monthsToGoal, parseAmount };
}
