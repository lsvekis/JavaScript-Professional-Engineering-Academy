const { assert } = academy;
function createFakeUserStore(initial = []) {
  const rows = new Map(initial.map((u) => [u.id, { ...u }]));
  return {
    findById: async (id) => (rows.has(id) ? { ...rows.get(id) } : null),
    save: async (u) => { rows.set(u.id, { ...u }); return u; },
    all: () => [...rows.values()]
  };
}
async function deactivateInactive(store, ids, daysSince) {
  let count = 0;
  for (const id of ids) {
    const u = await store.findById(id);
    if (u && u.active && daysSince(u.lastSeen) > 365) { await store.save({ ...u, active: false }); count++; }
  }
  return count;
}
const t = academy.tests();
t.test("deactivates only long-inactive users", async () => {
  const store = createFakeUserStore([{ id: 1, active: true, lastSeen: 400 }, { id: 2, active: true, lastSeen: 30 }, { id: 3, active: false, lastSeen: 900 }]);
  assert.equal(await deactivateInactive(store, [1, 2, 3, 4], (d) => d), 1);
  assert.deepEqual(store.all().map((u) => u.active), [false, true, false]);
});
t.run();
