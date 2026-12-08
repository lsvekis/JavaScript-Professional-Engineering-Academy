// createSubscriptions({ store, mailer, now }) returns { renewDue } where:
//   store.listActive() resolves to [{ id, email, renewsOn: "YYYY-MM-DD", plan }]
//   renewDue() renews every subscription whose renewsOn is on or before today's date (from now()):
//     - calls store.extend(id) for each
//     - calls mailer.send(email, "Your <plan> plan renewed") for each
//     - resolves to the list of renewed ids
// Then write a test "renews only due subscriptions" using a fake store, an academy.fn mailer and
// now = () => new Date("2026-12-07T10:00:00Z").
const { assert, fn } = academy;
const t = academy.tests();
t.run();
