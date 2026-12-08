const { assert, fn } = academy;
const realSender = { send: async () => { throw new Error("real network call in a test!"); } };
async function notifyUser(user, sender) {
  try { await realSender.send(user.email, "Hi"); } catch {}
}
const t = academy.tests();
t.test("notifies the user once", async () => {
  const mock = { send: fn(async () => {}) };
  await notifyUser({ email: "ada@example.com" }, mock);
  assert.equal(mock.send.callCount, 1);
});
t.run();
