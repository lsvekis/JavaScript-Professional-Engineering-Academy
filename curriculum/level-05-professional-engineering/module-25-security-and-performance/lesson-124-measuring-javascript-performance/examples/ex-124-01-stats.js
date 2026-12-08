const timings = [12, 11, 13, 12, 95, 12, 14, 11, 13, 12, 12, 40, 13, 12, 11, 12, 13, 12, 14, 12];
const sorted = [...timings].sort((a, b) => a - b);
const pct = (p) => sorted[Math.min(sorted.length - 1, Math.ceil((p / 100) * sorted.length) - 1)];
const mean = timings.reduce((s, x) => s + x, 0) / timings.length;
console.log("mean:", mean.toFixed(1), "ms");
console.log("median:", pct(50), "ms | p75:", pct(75), "ms | p95:", pct(95), "ms | max:", sorted.at(-1), "ms");
