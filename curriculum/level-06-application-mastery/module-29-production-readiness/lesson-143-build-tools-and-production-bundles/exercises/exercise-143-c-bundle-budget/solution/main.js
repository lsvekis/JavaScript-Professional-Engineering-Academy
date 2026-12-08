function checkBudgets(chunks, budgets) {
  let ok = true;
  const lines = [...chunks].sort((a, b) => b.gzipBytes - a.gzipBytes).map((c) => {
    const kb = c.gzipBytes / 1024;
    const budget = budgets[c.name] ?? budgets["*"];
    if (budget === undefined) return c.name + " " + kb.toFixed(1) + " KB (no budget)";
    if (kb > budget) { ok = false; return c.name + " " + kb.toFixed(1) + " KB / " + budget + " KB over by " + (kb - budget).toFixed(1) + " KB"; }
    return c.name + " " + kb.toFixed(1) + " KB / " + budget + " KB ok";
  });
  return { ok, lines };
}
const chunks = [
  { name: "main", bytes: 410000, gzipBytes: 128000 },
  { name: "vendor", bytes: 900000, gzipBytes: 240000 },
  { name: "admin", bytes: 120000, gzipBytes: 30000 }
];
const result = checkBudgets(chunks, { main: 150, vendor: 200, "*": 50 });
console.log(result.ok);
console.log(result.lines.join("\n"));
