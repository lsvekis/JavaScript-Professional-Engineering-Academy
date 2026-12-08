const times = [20, 21, 19, 22, 20, 300, 21];
const result = times.reduce((s, t) => s + t, 0) / times.length;
console.log("typical time:", result, "ms");
