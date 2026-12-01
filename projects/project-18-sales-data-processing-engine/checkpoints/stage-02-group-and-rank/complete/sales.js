// sales.js · sales processing. Pure functions: text in, summaries out.

// Parses CSV text with a header row. Returns { rows, errors } where errors lists unreadable line numbers.
function parseCsv(text) {
  const rows = [], errors = [];
  let keys = null;
  text.split("\n").forEach((raw, i) => {
    const line = raw.trim();
    if (line === "") return;
    if (keys === null) { keys = line.split(","); return; }
    const values = line.split(",");
    const row = Object.fromEntries(keys.map((k, j) => [k, values[j]]));
    row.units = Number(row.units);
    row.unitPrice = Number(row.unitPrice);
    if (values.length !== keys.length || !Number.isFinite(row.units) || !Number.isFinite(row.unitPrice)) errors.push(i + 1);
    else rows.push(row);
  });
  return { rows, errors };
}

// Revenue for one row.
function revenue({ units, unitPrice }) {
  return Math.round(units * unitPrice * 100) / 100;
}

// Total revenue.
function totalRevenue(rows) {
  return Math.round(rows.reduce((sum, r) => sum + revenue(r), 0) * 100) / 100;
}

// Distinct values in a column, sorted.
function uniqueValues(rows, key) {
  return [...new Set(rows.map((r) => r[key]))].sort();
}

// Revenue per value of a column: { North: 196.44, ... }.
function sumBy(rows, key) {
  const totals = new Map();
  for (const r of rows) totals.set(r[key], (totals.get(r[key]) ?? 0) + revenue(r));
  return Object.fromEntries([...totals].map(([k, v]) => [k, Math.round(v * 100) / 100]));
}

// Totals ranked from highest to lowest.
function ranked(totals) {
  return Object.entries(totals).map(([key, total]) => ({ key, total })).sort((a, b) => b.total - a.total);
}

// Revenue per month in date order: [{ month, total }].
function monthlyRevenue(rows) {
  // TODO (stage 3): total revenue per month using date.slice(0, 7); months in date order
  return [];
}

// Adds the percentage change from the previous month.
function growth(months) {
  // TODO (stage 3): add change: null for the first month, then (this − previous) ÷ previous × 100 rounded to one decimal
  return months.map((m) => ({ ...m, change: null }));
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { parseCsv, revenue, totalRevenue, uniqueValues, sumBy, ranked, monthlyRevenue, growth };
}
