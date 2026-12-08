const { assert, fn } = academy;
async function placeOrder(order, { payments, mailer }) {
  const charge = await payments.charge(order.totalCents, order.card);
  if (!charge.approved) return { ok: false, reason: charge.reason };
  await mailer.send(order.email, "Order confirmed: " + order.id);
  return { ok: true };
}
const t = academy.tests();
t.test("sends one confirmation when payment is approved", async () => {
  const payments = { charge: fn().mockResolvedValue({ approved: true }) };
  const mailer = { send: fn().mockResolvedValue({}) };
  const result = await placeOrder({ id: "A1", totalCents: 2599, card: "tok_test", email: "ada@example.com" }, { payments, mailer });
  assert.deepEqual(result, { ok: true });
  assert.equal(mailer.send.callCount, 1);
  assert.deepEqual(mailer.send.calls[0], ["ada@example.com", "Order confirmed: A1"]);
});
t.test("sends nothing when payment is declined", async () => {
  const payments = { charge: fn().mockResolvedValue({ approved: false, reason: "card declined" }) };
  const mailer = { send: fn() };
  assert.deepEqual(await placeOrder({ id: "A2", totalCents: 100, card: "tok_test" }, { payments, mailer }), { ok: false, reason: "card declined" });
  assert.equal(mailer.send.callCount, 0);
});
t.run();
