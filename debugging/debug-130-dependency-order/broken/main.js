const tasks = [{ id: "ui", days: 3, after: ["api"] }, { id: "db", days: 1, after: [] }, { id: "api", days: 4, after: ["db"] }];
const finish = {};
const out = [];
for (const t of tasks) {
  const start = Math.max(0, ...t.after.map((a) => finish[a] ?? 0));
  finish[t.id] = start + t.days;
  out.push([t.id, start, finish[t.id]]);
}
out.sort((a, b) => a[1] - b[1]).forEach(([id, s, f]) => console.log(id + " " + s + "-" + f));
