// accounts is a repository: get(id) -> copy or null, save(account).
// createTransferService(accounts) returns { transfer(fromId, toId, points) } which:
//   throws Error("Points must be a positive whole number") unless points is a positive integer
//   throws Error("Unknown account <id>") for a missing account (check from first)
//   throws Error("Cannot transfer to the same account") when fromId === toId
//   throws Error("Not enough points") when the sender has fewer points
//   otherwise saves both accounts and returns { from: <new balance>, to: <new balance> }
function createAccountRepo(initial) {
  const rows = new Map(initial.map((a) => [a.id, { ...a }]));
  return { get: (id) => (rows.has(id) ? { ...rows.get(id) } : null), save: (a) => rows.set(a.id, { ...a }) };
}
const accounts = createAccountRepo([{ id: "ada", points: 120 }, { id: "sam", points: 40 }]);
const service = createTransferService(accounts);
console.log(service.transfer("ada", "sam", 50));
for (const args of [["sam", "ada", 500], ["ada", "zoe", 5], ["ada", "ada", 5], ["ada", "sam", 2.5]]) {
  try { service.transfer(...args); } catch (e) { console.log(e.message); }
}
console.log(accounts.get("ada").points, accounts.get("sam").points);
