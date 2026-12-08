const tasks = [{ id: "ui", days: 3, after: ["api"] }, { id: "db", days: 1, after: [] }, { id: "api", days: 4, after: ["db"] }];
const byId = new Map(tasks.map((t) => [t.id, t]));
const finish = {};
const calc = (id) => finish[id] ?? (finish[id] = Math.max(0, ...byId.get(id).after.map(calc)) + byId.get(id).days);
const out = tasks.map((t) => [t.id, calc(t.id) - t.days, calc(t.id)]);
out.sort((a, b) => a[1] - b[1]).forEach(([id, s, f]) => console.log(id + " " + s + "-" + f));
