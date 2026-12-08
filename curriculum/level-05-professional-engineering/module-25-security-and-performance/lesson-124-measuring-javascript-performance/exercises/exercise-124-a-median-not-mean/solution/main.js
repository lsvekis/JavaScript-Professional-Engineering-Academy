const times = [20, 21, 19, 22, 20, 300, 21];
const sorted = [...times].sort((a, b) => a - b);
const result = sorted[Math.floor(sorted.length / 2)];
console.log("typical time:", result, "ms");
