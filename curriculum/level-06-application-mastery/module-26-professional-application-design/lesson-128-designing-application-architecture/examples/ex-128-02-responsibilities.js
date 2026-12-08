const tasks = [
  { name: "show available classes", trusted: false, secret: false, shared: true },
  { name: "check the booking limit", trusted: true, secret: false, shared: true },
  { name: "charge a card", trusted: true, secret: true, shared: false },
  { name: "highlight the selected day", trusted: false, secret: false, shared: false },
  { name: "validate the email format for quick feedback", trusted: false, secret: false, shared: false }
];
for (const t of tasks) {
  const where = t.secret || t.trusted ? "server" : t.shared ? "server API + client display" : "client";
  console.log(where.padEnd(27), t.name);
}
