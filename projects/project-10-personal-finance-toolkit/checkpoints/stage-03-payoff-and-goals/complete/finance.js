// finance.js · finance logic. Pure functions: no page access, so they can be tested. Results are estimates for learning, not financial advice.

// Rounds money to cents. Provided.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

// Formats money as $1,234.50. Provided.
function formatMoney(amount) {
  return "$" + amount.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

// Simple interest: interest on the principal only.
function simpleInterest(principal, ratePercent, years) {
  return roundMoney(principal * ratePercent / 100 * years);
}

// Balance after compounding: interest is added timesPerYear times a year.
function compoundBalance(principal, ratePercent, years, timesPerYear) {
  let balance = principal;
  const periods = years * timesPerYear;
  for (let i = 0; i < periods; i++) {
    balance += balance * ratePercent / 100 / timesPerYear;
  }
  return roundMoney(balance);
}

// Fixed monthly payment for a loan (standard amortisation formula).
function monthlyPayment(principal, annualRatePercent, months) {
  const r = annualRatePercent / 12 / 100;
  if (r === 0) return roundMoney(principal / months);
  return roundMoney(principal * r / (1 - (1 + r) ** -months));
}

// Total interest paid over the loan.
function totalInterest(payment, months, principal) {
  return roundMoney(payment * months - principal);
}

// Months to pay off a balance with a fixed payment. -1 when the payment never pays it off.
function monthsToPayOff(balance, annualRatePercent, payment) {
  const r = annualRatePercent / 12 / 100;
  if (payment <= balance * r) return -1;
  let months = 0;
  while (balance > 0 && months < 1200) {
    balance = balance + balance * r - payment;
    months++;
  }
  return balance > 0 ? -1 : months;
}

// Months of deposits (with monthly interest) to reach a savings goal.
function monthsToSave(goal, deposit, annualRatePercent) {
  if (deposit <= 0) return -1;
  const r = annualRatePercent / 12 / 100;
  let saved = 0, months = 0;
  while (saved < goal && months < 1200) {
    saved = saved + saved * r + deposit;
    months++;
  }
  return months;
}

// Checks a number typed in a field. Returns { ok: true, value } or { ok: false, error }.
function parseNumber(text, max) {
  // TODO (stage 4): reject empty text, non-numbers, negatives and values above max
  return { ok: true, value: Number(text) };
}

// The first rows of a loan schedule as text.
function scheduleText(principal, annualRatePercent, months, rows) {
  // TODO (stage 4): one line per month for the first rows months: "Month 1: interest $100.00, principal $286.66, balance $19,713.34", joined with "\n"
  return "";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { roundMoney, formatMoney, simpleInterest, compoundBalance, monthlyPayment, totalInterest, monthsToPayOff, monthsToSave, parseNumber, scheduleText };
}
