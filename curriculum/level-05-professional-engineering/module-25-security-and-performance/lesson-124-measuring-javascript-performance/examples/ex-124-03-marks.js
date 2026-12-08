performance.clearMarks(); performance.clearMeasures();   // start from a clean timeline
performance.mark("load-start");
const rows = Array.from({ length: 5000 }, (_, i) => ({ id: i, price: (i * 37) % 100 }));
performance.mark("load-end");
const expensive = rows.filter((r) => r.price > 90).map((r) => r.id);
performance.mark("filter-end");
performance.measure("load", "load-start", "load-end");
performance.measure("filter", "load-end", "filter-end");
for (const m of performance.getEntriesByType("measure")) console.log(m.name, "measured:", m.duration >= 0);
console.log("expensive rows:", expensive.length);
