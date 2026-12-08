const tasks = [
  { id: "schema", days: 2, after: [] },
  { id: "auth", days: 3, after: ["schema"] },
  { id: "repo", days: 2, after: ["schema"] },
  { id: "api", days: 4, after: ["repo", "auth"] },
  { id: "ui", days: 5, after: ["api"] },
  { id: "content", days: 3, after: [] }
];
const finish = {}, via = {};
for (const t of tasks) {
  const prev = t.after.reduce((best, a) => (finish[a] > (finish[best] ?? -1) ? a : best), null);
  finish[t.id] = (prev ? finish[prev] : 0) + t.days;
  via[t.id] = prev;
}
const end = Object.keys(finish).reduce((a, b) => (finish[b] > finish[a] ? b : a));
const path = [];
for (let t = end; t; t = via[t]) path.unshift(t);
console.log("finishes on day", finish[end], "| critical path:", path.join(" -> "));
console.log("content has slack of", finish[end] - finish.content, "days");
