const ms = [42, 1800, 38, 51, 47, 1200, 39, 44, 41, 45];
const p = (values, q) => values[Math.ceil((q / 100) * values.length) - 1];
console.log("p95: " + p(ms, 95) + " ms");
