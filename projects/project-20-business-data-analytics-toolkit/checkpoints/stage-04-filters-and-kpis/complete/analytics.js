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
  const stats = new Map();
  for (const { customer, total } of enriched) {
    const s = stats.get(customer) ?? { customer, orders: 0, revenue: 0 };
    stats.set(customer, { ...s, orders: s.orders + 1, revenue: Math.round((s.revenue + total) * 100) / 100 });
  }
  return [...stats.values()].sort((a, b) => b.revenue - a.revenue);
}

// Revenue per product, best first.
function topProducts(orders) {
  const totals = {};
  for (const { sku, qty, price } of orders.flatMap((o) => o.items)) totals[sku] = Math.round(((totals[sku] ?? 0) + qty * price) * 100) / 100;
  return Object.entries(totals).map(([sku, revenue]) => ({ sku, revenue })).sort((a, b) => b.revenue - a.revenue);
}

// Share of customers who ordered more than once, as a whole-number percentage.
function repeatRate(orders) {
  const counts = new Map();
  for (const { customerId } of orders) counts.set(customerId, (counts.get(customerId) ?? 0) + 1);
  if (counts.size === 0) return 0;
  const repeat = [...counts.values()].filter((n) => n > 1).length;
  return Math.round(repeat / counts.size * 100);
}

// A reusable filter (a closure) for a date range and a country.
function createFilter({ from = "", to = "", country = "" } = {}) {
  return (order) => (from === "" || order.date >= from) && (to === "" || order.date <= to) && (country === "" || order.country === country);
}

// Key figures for a list of enriched orders.
function kpis(enriched) {
  return {
    orders: enriched.length,
    revenue: Math.round(enriched.reduce((sum, o) => sum + o.total, 0) * 100) / 100,
    average: averageOrderValue(enriched),
    customers: new Set(enriched.map((o) => o.customerId)).size,
  };
}

// Checks a date range (YYYY-MM-DD text). Returns "" when valid, or a message.
function validateRange(from, to) {
  if (from !== "" && to !== "" && from > to) return "The start date must be before the end date.";
  return "";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { orderTotal, enrichOrders, revenueBy, averageOrderValue, customerStats, topProducts, repeatRate, createFilter, kpis, validateRange };
}
