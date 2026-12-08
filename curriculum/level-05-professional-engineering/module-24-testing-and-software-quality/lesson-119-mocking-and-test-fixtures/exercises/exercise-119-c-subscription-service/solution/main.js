function createSubscriptions({ store, mailer, now }) {
  return {
    async renewDue() {
      const today = now().toISOString().slice(0, 10);
      const renewed = [];
      for (const s of await store.listActive()) {
        if (s.renewsOn > today) continue;
        await store.extend(s.id);
        await mailer.send(s.email, "Your " + s.plan + " plan renewed");
        renewed.push(s.id);
      }
      return renewed;
    }
  };
}
const { assert, fn } = academy;
const t = academy.tests();
t.test("renews only due subscriptions", async () => {
  const subs = [
    { id: 1, email: "a@example.com", renewsOn: "2026-12-06", plan: "Basic" },
    { id: 2, email: "b@example.com", renewsOn: "2026-12-07", plan: "Pro" },
    { id: 3, email: "c@example.com", renewsOn: "2026-12-08", plan: "Basic" }
  ];
  const store = { listActive: async () => subs, extend: fn(async () => {}) };
  const mailer = { send: fn(async () => {}) };
  const service = createSubscriptions({ store, mailer, now: () => new Date("2026-12-07T10:00:00Z") });
  assert.deepEqual(await service.renewDue(), [1, 2]);
  assert.deepEqual(store.extend.calls, [[1], [2]]);
  assert.deepEqual(mailer.send.calls[1], ["b@example.com", "Your Pro plan renewed"]);
});
t.run();
