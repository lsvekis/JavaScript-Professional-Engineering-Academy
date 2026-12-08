function schedule(tasks) {
  const byId = new Map(tasks.map((t) => [t.id, t]));
  const result = {};
  function calc(id) {
    if (result[id]) return result[id];
    const t = byId.get(id);
    if (!t) throw new Error("Unknown dependency: " + id);
    const start = Math.max(0, ...t.after.map((a) => calc(a).finish));
    return (result[id] = { start, finish: start + t.days });
  }
  const ordered = {};
  for (const t of tasks) ordered[t.id] = calc(t.id);
  return ordered;
}
const tasks = [
  { id: "ui", days: 3, after: ["api"] },
  { id: "api", days: 2, after: ["db", "auth"] },
  { id: "db", days: 1, after: [] },
  { id: "auth", days: 2, after: ["db"] }
];
console.log(JSON.stringify(schedule(tasks)));
