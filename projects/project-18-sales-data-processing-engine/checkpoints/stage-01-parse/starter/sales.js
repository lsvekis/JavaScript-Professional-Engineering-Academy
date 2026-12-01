// sales.js · sales processing. Pure functions: text in, summaries out.

// Parses CSV text with a header row. Returns { rows, errors } where errors lists unreadable line numbers.
function parseCsv(text) {
  // TODO (stage 1): split into lines, skip blank ones; the first non-blank line is the header; build an object per line; convert units and unitPrice with Number; report bad lines by their line number
  return { rows: [], errors: [] };
}

// Revenue for one row.
function revenue({ units, unitPrice }) {
  // TODO (stage 1): units × unitPrice rounded to cents
  return 0;
}

// Total revenue.
function totalRevenue(rows) {
  // TODO (stage 1): sum of revenue for all rows, rounded
  return 0;
}

// Distinct values in a column, sorted.
function uniqueValues(rows, key) {
  // TODO (stage 2): the distinct values of a column, sorted (use a Set)
  return [];
}

// Revenue per value of a column: { North: 196.44, ... }.
function sumBy(rows, key) {
  // TODO (stage 2): use a Map from the column value to the revenue total; return a plain object with rounded totals
  return {};
}

// Totals ranked from highest to lowest.
function ranked(totals) {
  // TODO (stage 2): Object.entries sorted by total (highest first) as [{ key, total }]
  return [];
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
