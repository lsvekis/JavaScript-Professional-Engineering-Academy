const brief = {
  problem: "Members forget booked classes, so 20% of places are wasted",
  users: ["member", "front desk"],
  goals: [{ metric: "no-show rate", from: 20, to: 10, unit: "%" }],
  constraints: ["existing website", "no budget for SMS"],
  assumptions: ["members check email daily"]
};
const candidates = [
  { text: "Email a reminder 24 hours before a booked class", supports: "no-show rate", violates: null },
  { text: "Send SMS reminders", supports: "no-show rate", violates: "no budget for SMS" },
  { text: "Front desk sees no-shows per class", supports: "no-show rate", violates: null }
];
console.log("Goal:", brief.goals.map((g) => `${g.metric} ${g.from}${g.unit} -> ${g.to}${g.unit}`).join("; "));
for (const c of candidates) console.log(c.violates ? "✗" : "✓", c.text + (c.violates ? " (conflicts with: " + c.violates + ")" : ""));
console.log("Check assumption:", brief.assumptions[0]);
