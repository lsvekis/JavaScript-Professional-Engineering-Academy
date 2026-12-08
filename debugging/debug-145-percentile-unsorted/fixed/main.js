const ms = [42, 1800, 38, 51, 47, 1200, 39, 44, 41, 45];
const p = (values, q) => { const sorted = [...values].sort((a, b) => a - b); return sorted[Math.ceil((q / 100) * sorted.length) - 1]; };
console.log("p95: " + p(ms, 95) + " ms");
