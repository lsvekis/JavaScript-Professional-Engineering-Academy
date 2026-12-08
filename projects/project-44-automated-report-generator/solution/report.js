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
  return "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

// A Markdown table as an array of lines.
function mdTable(headers, rows) {
  const line = (cells) => "| " + cells.join(" | ") + " |";
  return [line(headers), line(headers.map((h, i) => (i === 0 ? "---" : "---:"))), ...rows.map(line)];
}

// The Markdown report for one month.
function buildReport(sales, { month, title = "Sales report" }) {
  const name = (m) => new Date(m + "-01T00:00:00Z").toLocaleString("en-US", { month: "long", year: "numeric", timeZone: "UTC" });
  const d = new Date(month + "-01T00:00:00Z");
  d.setUTCMonth(d.getUTCMonth() - 1);
  const prevMonth = d.toISOString().slice(0, 7);
  const rows = filterMonth(sales, month);
  const revenue = (list) => round2(list.reduce((s, x) => s + x.units * x.price, 0));
  const now = revenue(rows);
  const before = revenue(filterMonth(sales, prevMonth));
  const change = before === 0 ? "No sales in " + name(prevMonth) + " to compare." : now === before ? "Revenue is unchanged on " + name(prevMonth) + "." : "Revenue is " + (now > before ? "up " : "down ") + Math.round((Math.abs(now - before) / before) * 100) + "% on " + name(prevMonth) + ".";
  const table = (key, label, limit) => mdTable([label, "Units", "Revenue"], totalsBy(rows, key).slice(0, limit).map((t) => [t.key, String(t.units), money(t.revenue)]));
  return [
    "# " + title + ": " + name(month),
    "",
    "Total revenue " + money(now) + " from " + rows.length + " sales (" + rows.reduce((s, x) => s + x.units, 0) + " units). " + change,
    "",
    "## By region",
    "",
    ...table("region", "Region"),
    "",
    "## Top products",
    "",
    ...table("product", "Product", 3),
  ].join("\n");
}

// Runs one command. env holds the environment variables (process.env in Node).
async function runCli(args, { fs, env = {} }) {
  const [command = "help"] = args;
  const fail = (line) => ({ output: [line], code: 1 });
  const load = async () => JSON.parse(await fs.readFile(flag(args, "data") || "sales.json", "utf8"));
  if (command === "generate") {
    const month = flag(args, "month");
    if (!/^\d{4}-(0[1-9]|1[0-2])$/.test(month || "")) return fail("Usage: generate --month YYYY-MM [--data sales.json]");
    let sales;
    try {
      sales = await load();
    } catch (e) {
      return fail(e.code === "ENOENT" ? "Data file not found: " + (flag(args, "data") || "sales.json") : "The data file is not valid JSON.");
    }
    if (filterMonth(sales, month).length === 0) return fail("No sales in " + month + ".");
    const report = buildReport(sales, { month, title: env.REPORT_TITLE || "Sales report" });
    const file = "reports/" + month + "-sales.md";
    await fs.mkdir("reports", { recursive: true });
    await fs.writeFile(file, report + "\n");
    return { output: ["Wrote " + file + " (" + report.split("\n").length + " lines)"], code: 0 };
  }
  if (command === "months") {
    const sales = await load();
    const counts = {};
    for (const s of sales) counts[s.date.slice(0, 7)] = (counts[s.date.slice(0, 7)] || 0) + 1;
    return { output: Object.keys(counts).sort().map((m) => m + ": " + counts[m] + " sales"), code: 0 };
  }
  if (command === "help") return { output: ["Commands:", "  generate --month YYYY-MM [--data sales.json]", "  months", "Environment: REPORT_TITLE sets the report title."], code: 0 };
  return fail("Unknown command: " + command + ". Try help.");
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { flag, round2, filterMonth, totalsBy, money, mdTable, buildReport, runCli };
}
