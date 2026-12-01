// subs.js · subscription logic. Pure functions that compare costs on a monthly basis.

// The cost of one subscription per month.
function monthlyCost({ price, cycle }) {
  const perMonth = cycle === "weekly" ? price * 52 / 12 : cycle === "yearly" ? price / 12 : price;
  return Math.round(perMonth * 100) / 100;
}

// Total monthly cost.
function totalMonthly(subs) {
  return Math.round(subs.reduce((sum, s) => sum + monthlyCost(s), 0) * 100) / 100;
}

// Total yearly cost.
function totalYearly(subs) {
  return Math.round(totalMonthly(subs) * 12 * 100) / 100;
}

// Monthly cost per category.
function byCategory(subs) {
  const totals = {};
  for (const s of subs) totals[s.category] = Math.round(((totals[s.category] ?? 0) + monthlyCost(s)) * 100) / 100;
  return totals;
}

// Names of the n most expensive subscriptions per month.
function mostExpensive(subs, n) {
  return [...subs].sort((a, b) => monthlyCost(b) - monthlyCost(a)).slice(0, n).map((s) => s.name);
}

// Names of subscriptions not used for more than a number of days.
function unused(subs, days) {
  // TODO (stage 3): names of subscriptions whose lastUsedDays is more than days
  return [];
}

// What cancelling some subscriptions saves. cancelled is a Set of names.
function savings(subs, cancelled) {
  // TODO (stage 3): keep the subscriptions whose name is in the cancelled Set; return { monthly, yearly }
  return { monthly: 0, yearly: 0 };
}

// Problems with a new subscription. An empty object means it is valid.
function validateSubscription({ name, price, cycle }, subs) {
  // TODO (stage 3): errors object: name required and not already used; price a number above 0; cycle weekly, monthly or yearly
  return {};
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { monthlyCost, totalMonthly, totalYearly, byCategory, mostExpensive, unused, savings, validateSubscription };
}
