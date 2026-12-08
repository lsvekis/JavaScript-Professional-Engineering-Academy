// report.js · monthly sales reports. Filters and totals the data, writes a Markdown report with tables and a month-on-month comparison, and saves it to reports/.

// The value after --name in the arguments, or undefined.
const flag = (args, name) => {
  const i = args.indexOf("--" + name);
  return i >= 0 ? args[i + 1] : undefined;
};
const round2 = (n) => Math.round(n * 100) / 100;

// The sales in one month ("2026-03").
function filterMonth(sales, month) {
  return sales.filter((s) => s.date.startsWith(month + "-"));
}

// Totals per value of key: [{ key, units, revenue }], highest revenue first.
function totalsBy(sales, key) {
  const groups = new Map();
  for (const s of sales) {
    const g = groups.get(s[key]) || { key: s[key], units: 0, revenue: 0 };
    g.units += s.units;
    g.revenue += s.units * s.price;
    groups.set(s[key], g);
  }
  return [...groups.values()].map((g) => ({ ...g, revenue: round2(g.revenue) })).sort((a, b) => b.revenue - a.revenue);
}

// $1,234.50
function money(n) {
  // TODO (stage 2): '$' + toLocaleString('en-US') with exactly two decimals
  return "$" + n;
}

// A Markdown table as an array of lines.
function mdTable(headers, rows) {
  // TODO (stage 2): header row, then '| --- | ---: | …' (first column left, others right), then one line per row; cells joined with ' | ' inside '| … |'
  return [];
}

// The Markdown report for one month.
function buildReport(sales, { month, title = "Sales report" }) {
  // TODO (stage 2): the month's sales; the title line '# <title>: March 2026'; total line with the comparison against the previous month; '## By region' and '## Top products' (top 3) tables; returns the lines joined by \n
  return "";
}

// Runs one command. env holds the environment variables (process.env in Node).
async function runCli(args, { fs, env = {} }) {
  // TODO (stage 3): generate: check --month matches YYYY-MM, read the data file (default sales.json), refuse an empty month, mkdir reports (recursive) and write reports/<month>-sales.md; months: '<month>: n sales' per month; title from env.REPORT_TITLE
  return { output: ["runCli is not written yet."], code: 1 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { flag, round2, filterMonth, totalsBy, money, mdTable, buildReport, runCli };
}
