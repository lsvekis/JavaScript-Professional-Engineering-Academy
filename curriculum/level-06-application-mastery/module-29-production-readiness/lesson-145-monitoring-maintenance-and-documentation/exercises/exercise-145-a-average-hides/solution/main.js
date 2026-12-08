const ms = [100, 100, 100, 100, 100, 100, 100, 100, 100, 5000];
const mean = ms.reduce((s, x) => s + x, 0) / ms.length;
console.log("mean:", mean, "ms");
const sorted = [...ms].sort((a, b) => a - b);
console.log("p90:", sorted[8], "ms");
console.log("max:", Math.max(...ms), "ms");
