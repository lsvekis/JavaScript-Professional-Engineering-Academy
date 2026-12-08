function createAccountRepo(initial) {
  const rows = new Map(initial.map((a) => [a.id, { ...a }]));
  return { get: (id) => (rows.has(id) ? { ...rows.get(id) } : null), save: (a) => rows.set(a.id, { ...a }) };
}
function createTransferService(accounts) {
  return {
    transfer(fromId, toId, points) {
      if (!Number.isInteger(points) || points <= 0) throw new Error("Points must be a positive whole number");
      const from = accounts.get(fromId);
      if (!from) throw new Error("Unknown account " + fromId);
      const to = accounts.get(toId);
      if (!to) throw new Error("Unknown account " + toId);
      if (fromId === toId) throw new Error("Cannot transfer to the same account");
      if (from.points < points) throw new Error("Not enough points");
      from.points -= points; to.points += points;
      accounts.save(from); accounts.save(to);
      return { from: from.points, to: to.points };
    }
  };
}
const accounts = createAccountRepo([{ id: "ada", points: 120 }, { id: "sam", points: 40 }]);
const service = createTransferService(accounts);
console.log(service.transfer("ada", "sam", 50));
for (const args of [["sam", "ada", 500], ["ada", "zoe", 5], ["ada", "ada", 5], ["ada", "sam", 2.5]]) {
  try { service.transfer(...args); } catch (e) { console.log(e.message); }
}
console.log(accounts.get("ada").points, accounts.get("sam").points);
