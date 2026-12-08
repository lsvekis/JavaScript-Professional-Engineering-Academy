const rows = new Map([["ada", { id: "ada", points: 100 }]]);
const repo = { get: (id) => (rows.has(id) ? { ...rows.get(id) } : null), save: (a) => rows.set(a.id, { ...a }) };
function transfer(fromId, toId, points) {
  const from = repo.get(fromId);
  from.points -= points;
  repo.save(from);
  const to = repo.get(toId);
  if (!to) throw new Error("Unknown account " + toId);
  to.points += points;
  repo.save(to);
}
try { transfer("ada", "zoe", 30); } catch (e) { console.log(e.message); }
console.log("ada", repo.get("ada").points);
