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
  // TODO (stage 1): hourly rate × hours per week × 52 weeks ÷ 12 months, rounded with roundMoney
  return 0;
}

// Total of the four monthly expenses.
function totalExpenses(rent, food, transport, other) {
  // TODO (stage 1): add the four amounts and round
  return 0;
}

// What is left after expenses (negative when overspending).
function remaining(income, expenses) {
  // TODO (stage 1): income minus expenses, rounded (it can be negative)
  return 0;
}

// Budget status from income and expenses.
function budgetStatus(income, expenses) {
  // TODO (stage 2): return "Over budget", "Tight" (less than 10% of income left) or "Healthy"
  return "";
}

// The 50/30/20 rule: the amount for "needs", "wants" or "savings".
function ruleAmount(income, kind) {
  // TODO (stage 2): use a switch: "needs" is 50%, "wants" 30%, "savings" 20% of income; anything else is 0
  return 0;
}

// Percentage of income that is saved, to one decimal place.
function savingsRate(income, saved) {
  // TODO (stage 2): percentage of income saved, rounded to one decimal; 0 when income is 0 or less
  return 0;
}

// Months of saving needed to reach a goal (-1 when nothing is saved each month).
function monthsToGoal(goal, monthlySaving) {
  // TODO (stage 3): count months with a while loop until the saved total reaches the goal; return -1 if monthlySaving is 0 or less
  return -1;
}

// Checks one amount typed in a field. Returns { ok: true, value } or { ok: false, error }.
function parseAmount(text) {
  // TODO (stage 3): convert the text; reject empty text, non-numbers and negative amounts
  return { ok: true, value: Number(text) };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { roundMoney, formatMoney, monthlyIncome, totalExpenses, remaining, budgetStatus, ruleAmount, savingsRate, monthsToGoal, parseAmount };
}
