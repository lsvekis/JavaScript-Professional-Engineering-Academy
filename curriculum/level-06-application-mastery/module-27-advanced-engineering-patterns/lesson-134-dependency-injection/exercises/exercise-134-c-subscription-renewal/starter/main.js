// createRenewalJob({ subscriptions, billing, mailer, clock }) returns run() which, for every subscription
// returned by subscriptions.dueBefore(clock()):
//   calls billing.charge(sub.customer, sub.priceCents) -> { ok: true } or { ok: false, reason }
//   on success: subscriptions.extend(sub.id) and mailer.send(sub.customer, "Renewed")
//   on failure: mailer.send(sub.customer, "Payment failed: " + reason)
// run() returns { renewed: <count>, failed: <count> }.
const now = Date.UTC(2026, 5, 1);
const subs = [{ id: 1, customer: "ada", priceCents: 900, renewsAt: now - 1 }, { id: 2, customer: "sam", priceCents: 900, renewsAt: now - 1 }, { id: 3, customer: "zoe", priceCents: 900, renewsAt: now + 1 }];
const extended = [], mail = [];
const job = createRenewalJob({
  subscriptions: { dueBefore: (t) => subs.filter((s) => s.renewsAt <= t), extend: (id) => extended.push(id) },
  billing: { charge: (c) => (c === "sam" ? { ok: false, reason: "card expired" } : { ok: true }) },
  mailer: { send: (to, text) => mail.push(to + ": " + text) },
  clock: () => now
});
console.log(job.run());
console.log(extended, mail);
