const reqs = [
  { id: "R1", text: "Book a class", priority: "must", days: 4 },
  { id: "R2", text: "Cancel a booking", priority: "must", days: 2 },
  { id: "R3", text: "Waiting list", priority: "should", days: 3 },
  { id: "R4", text: "Gift cards", priority: "could", days: 5 },
  { id: "R5", text: "Native mobile app", priority: "wont", days: 30 }
];
const order = ["must", "should", "could", "wont"];
const budget = 10;
let used = 0;
for (const p of order) {
  const group = reqs.filter((r) => r.priority === p);
  const days = group.reduce((s, r) => s + r.days, 0);
  const fits = p !== "wont" && used + days <= budget;
  if (fits) used += days;
  console.log(p.toUpperCase().padEnd(6), group.map((r) => r.id).join(", ").padEnd(7), days + " days", p === "wont" ? "(not this release)" : fits ? "scheduled" : "does not fit");
}
console.log("scheduled:", used, "of", budget, "days");
