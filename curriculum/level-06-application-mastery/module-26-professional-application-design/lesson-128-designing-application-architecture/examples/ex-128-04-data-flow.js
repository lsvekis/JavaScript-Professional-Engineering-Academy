const flow = [
  { step: "form", layer: "ui", checks: ["required fields", "date format"] },
  { step: "POST /bookings", layer: "api", checks: ["signed in", "schema"] },
  { step: "bookClass()", layer: "application", checks: ["7-day limit", "class not full"] },
  { step: "bookingRepo.save()", layer: "data", checks: ["UNIQUE(member, class)"] },
  { step: "201 response", layer: "api", checks: [] },
  { step: "confirmation", layer: "ui", checks: [] }
];
flow.forEach((f, i) => console.log(String(i + 1) + ".", f.step.padEnd(19), f.layer.padEnd(12), f.checks.join(", ") || "-"));
const serverChecks = flow.filter((f) => f.layer !== "ui").flatMap((f) => f.checks);
console.log("checks the server enforces:", serverChecks.length);
