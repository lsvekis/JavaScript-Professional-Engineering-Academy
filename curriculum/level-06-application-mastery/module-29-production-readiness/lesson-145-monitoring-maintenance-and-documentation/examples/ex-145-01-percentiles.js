const ms = [42, 38, 51, 47, 39, 44, 1200, 41, 45, 50, 36, 48, 43, 2400, 40, 46, 49, 37, 44, 41];
const sorted = [...ms].sort((a, b) => a - b);
const pct = (p) => sorted[Math.min(sorted.length - 1, Math.ceil((p / 100) * sorted.length) - 1)];
const mean = ms.reduce((s, x) => s + x, 0) / ms.length;
console.log("mean", Math.round(mean), "ms");
console.log("p50", pct(50), "ms | p95", pct(95), "ms | p99", pct(99), "ms");
console.log("requests over 1 s:", ms.filter((x) => x > 1000).length, "of", ms.length);
