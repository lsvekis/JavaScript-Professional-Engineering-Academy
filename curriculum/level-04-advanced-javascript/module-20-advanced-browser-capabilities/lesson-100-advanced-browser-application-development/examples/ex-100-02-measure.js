function slowSum(n) { let s = 0; for (let i = 0; i < n; i++) s += Math.sqrt(i); return s; }
function fastSum(n) { let s = 0; for (let i = 0; i < n; i += 100) s += Math.sqrt(i); return s; }
performance.mark("slow-start"); slowSum(1e6); performance.mark("slow-end");
performance.mark("fast-start"); fastSum(1e6); performance.mark("fast-end");
const slow = performance.measure("slow", "slow-start", "slow-end").duration;
const fast = performance.measure("fast", "fast-start", "fast-end").duration;
console.log("measures:", performance.getEntriesByType("measure").map((m) => m.name).join(", "));
console.log("fast is quicker:", fast < slow);
performance.clearMarks(); performance.clearMeasures();
console.log("entries after clearing:", performance.getEntriesByType("measure").length);
