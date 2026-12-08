function createRenewalJob({ subscriptions, billing, mailer, clock }) {
  return {
    run() {
      let renewed = 0, failed = 0;
      for (const sub of subscriptions.dueBefore(clock())) {
        const result = billing.charge(sub.customer, sub.priceCents);
        if (result.ok) { subscriptions.extend(sub.id); mailer.send(sub.customer, "Renewed"); renewed++; }
        else { mailer.send(sub.customer, "Payment failed: " + result.reason); failed++; }
      }
      return { renewed, failed };
    }
  };
}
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
