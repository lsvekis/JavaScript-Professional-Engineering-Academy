// analytics.js · analytics logic. Pure functions and small closures over the order data.

// Total of one order.
function orderTotal({ items }) {
  // TODO (stage 1): sum qty × price over the items, rounded to cents
  return 0;
}

// Orders joined to their customers, with totals.
function enrichOrders(orders, customers) {
  // TODO (stage 1): build a Map from id to customer, then map each order to { ...order, total, customer, country }; unknown customers are "Unknown" and "?"
  return orders.map((o) => ({ ...o, total: 0, customer: "Unknown", country: "?" }));
}

// Revenue per group. keyFn turns an order into its group, for example (o) => o.country.
function revenueBy(enriched, keyFn) {
  // TODO (stage 2): group by keyFn(order) and add the totals; round each; return a plain object
  return {};
}

// Average order value.
function averageOrderValue(enriched) {
  // TODO (stage 2): total revenue ÷ number of orders, rounded to cents; 0 for none
  return 0;
}

// Orders and revenue per customer, best first.
function customerStats(enriched) {
  // TODO (stage 3): group by customer name: { customer, orders, revenue }, sorted by revenue (highest first)
  return [];
}

// Revenue per product, best first.
function topProducts(orders) {
  // TODO (stage 3): flatMap every item, total qty × price per sku, return [{ sku, revenue }] best first
  return [];
}

// Share of customers who ordered more than once, as a whole-number percentage.
function repeatRate(orders) {
  // TODO (stage 3): percentage (whole number) of distinct customerIds that placed more than one order
  return 0;
}

// A reusable filter (a closure) for a date range and a country.
function createFilter({ from = "", to = "", country = "" } = {}) {
  // TODO (stage 4): return a function (order) => boolean that remembers from, to and country; empty values mean no limit
  return () => true;
}

// Key figures for a list of enriched orders.
function kpis(enriched) {
  // TODO (stage 4): { orders, revenue, average, customers } where customers counts distinct customerIds
  return { orders: enriched.length, revenue: 0, average: 0, customers: 0 };
}

// Checks a date range (YYYY-MM-DD text). Returns "" when valid, or a message.
function validateRange(from, to) {
  // TODO (stage 4): both dates may be empty; if both are set, from must not be after to
  return "";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { orderTotal, enrichOrders, revenueBy, averageOrderValue, customerStats, topProducts, repeatRate, createFilter, kpis, validateRange };
}
