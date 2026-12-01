// analytics.js · analytics logic. Pure functions and small closures over the order data.

// Total of one order.
function orderTotal({ items }) {
  return Math.round(items.reduce((sum, { qty, price }) => sum + qty * price, 0) * 100) / 100;
}

// Orders joined to their customers, with totals.
function enrichOrders(orders, customers) {
  const byId = new Map(customers.map((c) => [c.id, c]));
  return orders.map((o) => {
    const c = byId.get(o.customerId);
    return { ...o, total: orderTotal(o), customer: c?.name ?? "Unknown", country: c?.country ?? "?" };
  });
}

// Revenue per group. keyFn turns an order into its group, for example (o) => o.country.
function revenueBy(enriched, keyFn) {
  const totals = {};
  for (const o of enriched) {
    const key = keyFn(o);
    totals[key] = Math.round(((totals[key] ?? 0) + o.total) * 100) / 100;
  }
  return totals;
}

// Average order value.
function averageOrderValue(enriched) {
  if (enriched.length === 0) return 0;
  return Math.round(enriched.reduce((sum, o) => sum + o.total, 0) / enriched.length * 100) / 100;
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
