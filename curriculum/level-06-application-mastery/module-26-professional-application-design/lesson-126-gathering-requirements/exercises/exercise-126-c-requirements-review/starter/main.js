// review(reqs, budgetDays) returns an array of findings in this order:
//   1. for each requirement missing id, text, priority or days: "<id or ?>: missing <field>" (first missing field only)
//   2. for each duplicate id (second and later occurrences): "<id>: duplicate id"
//   3. for each text containing fast, easy, simple or user-friendly (any case): "<id>: vague wording"
//   4. if the total days of "must" requirements exceeds budgetDays: "musts need <n> days, budget is <budgetDays>"
const reqs = [
  { id: "R1", text: "Book a class", priority: "must", days: 5 },
  { id: "R2", text: "Easy cancellation", priority: "must", days: 4 },
  { id: "R2", text: "Waiting list", priority: "should", days: 3 },
  { id: "R4", text: "Monthly report", priority: "must" },
  { id: "R5", text: "Fast search", priority: "must", days: 3 }
];
for (const f of review(reqs, 10)) console.log(f);
