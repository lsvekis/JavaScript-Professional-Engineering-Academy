function createReminder({ mailer, clock }) {
  return {
    remind(bookings) {
      const soon = bookings.filter((b) => b.startsAt - clock() <= 60 * 60 * 1000 && b.startsAt > clock());
      soon.forEach((b) => mailer.send(b.email, "Starts soon: " + b.cls));
      return soon.length;
    }
  };
}
const send = academy.fn();
const now = 1_000_000;
const r = createReminder({ mailer: { send }, clock: () => now });
const count = r.remind([
  { email: "ada@example.com", cls: "Yoga", startsAt: now + 30 * 60 * 1000 },
  { email: "sam@example.com", cls: "Spin", startsAt: now + 3 * 60 * 60 * 1000 },
  { email: "zoe@example.com", cls: "Core", startsAt: now - 1 }
]);
console.log("reminded", count);
console.log(send.calls);
