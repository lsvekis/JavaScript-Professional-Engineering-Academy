const parts = [["intro", 0.5], ["journey", 2], ["decisions", 1], ["questions", 1.5]];
const total = parts.reduce((s, [, m]) => s + m, 0);
console.log("demo length:", total, "minutes");
