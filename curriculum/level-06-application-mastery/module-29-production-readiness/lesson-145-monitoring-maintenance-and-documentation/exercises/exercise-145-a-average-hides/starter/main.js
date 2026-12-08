const ms = [100, 100, 100, 100, 100, 100, 100, 100, 100, 5000];
const mean = ms.reduce((s, x) => s + x, 0) / ms.length;
console.log("mean:", mean, "ms");
