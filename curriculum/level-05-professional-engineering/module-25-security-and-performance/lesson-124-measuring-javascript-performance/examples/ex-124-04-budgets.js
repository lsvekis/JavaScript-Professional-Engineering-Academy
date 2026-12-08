const budgets = { "bundle.js (KB)": 170, "LCP p75 (ms)": 2500, "INP p75 (ms)": 200, "CLS p75": 0.1, "API p95 (ms)": 300 };
const measured = { "bundle.js (KB)": 182.4, "LCP p75 (ms)": 2140, "INP p75 (ms)": 240, "CLS p75": 0.04, "API p95 (ms)": 280 };
let failures = 0;
for (const [metric, limit] of Object.entries(budgets)) {
  const value = measured[metric], over = value > limit;
  if (over) failures++;
  console.log((over ? "✗ " : "✓ ") + metric.padEnd(15) + String(value).padStart(7) + " / " + limit);
}
console.log(failures ? failures + " budget(s) exceeded: fail the build" : "all budgets met");
