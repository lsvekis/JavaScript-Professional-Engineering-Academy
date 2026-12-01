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
  // TODO (stage 2): r = rate ÷ 12 ÷ 100; payment = principal × r ÷ (1 − (1 + r) ** −months); principal ÷ months when r is 0; round
  return 0;
}

// Total interest paid over the loan.
function totalInterest(payment, months, principal) {
  // TODO (stage 2): payment × months − principal, rounded
  return 0;
}

// Months to pay off a balance with a fixed payment. -1 when the payment never pays it off.
function monthsToPayOff(balance, annualRatePercent, payment) {
  // TODO (stage 3): each month add interest then subtract the payment; return -1 if the payment does not cover the first month's interest; stop after 1200 months
  return -1;
}

// Months of deposits (with monthly interest) to reach a savings goal.
function monthsToSave(goal, deposit, annualRatePercent) {
  // TODO (stage 3): each month add interest then the deposit; count months until the goal is reached; -1 if the deposit is 0 or less
  return -1;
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
