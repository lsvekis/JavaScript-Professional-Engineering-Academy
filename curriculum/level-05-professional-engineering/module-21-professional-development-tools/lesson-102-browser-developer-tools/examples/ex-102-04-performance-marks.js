performance.mark("render-start");
let html = "";
for (let i = 0; i < 2000; i++) html += "<li>Item " + i + "</li>";
performance.mark("render-end");
const m = performance.measure("render list", "render-start", "render-end");
console.log(m.name, "| entry type:", m.entryType, "| has duration:", m.duration >= 0);
console.log("long task?", m.duration > 50 ? "yes: split the work" : "no");
console.log("html length:", html.length);
