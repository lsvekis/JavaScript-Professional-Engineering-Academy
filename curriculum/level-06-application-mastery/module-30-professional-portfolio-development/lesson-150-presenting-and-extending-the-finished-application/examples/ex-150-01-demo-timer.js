const plan = [
  { part: "Problem and user", seconds: 40, priority: 1 },
  { part: "Main journey: book a class", seconds: 120, priority: 1 },
  { part: "Admin timetable editor", seconds: 90, priority: 3 },
  { part: "Decision: localStorage then API", seconds: 60, priority: 2 },
  { part: "Testing and accessibility", seconds: 45, priority: 2 },
  { part: "Roadmap", seconds: 30, priority: 2 }
];
const limit = 300;
let total = plan.reduce((s, p) => s + p.seconds, 0);
console.log("planned:", total, "s");
const cut = [];
for (const p of [...plan].sort((a, b) => b.priority - a.priority)) {
  if (total <= limit) break;
  total -= p.seconds; cut.push(p.part);
}
console.log("cut:", cut.join(", ") || "nothing");
console.log("final:", total, "s");
