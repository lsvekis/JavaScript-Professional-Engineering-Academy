const tasks = [
  { id: "setup", days: 1 },
  { id: "booking schema", days: 1 },
  { id: "booking API", days: 2 },
  { id: "booking form", days: 2 },
  { id: "confirmation email", days: 2 },
  { id: "booking tests", days: 2 },
  { id: "deploy", days: 1 }
];
const tooBig = tasks.filter((t) => t.days > 2).map((t) => t.id);
console.log(tooBig.length ? "split: " + tooBig.join(", ") : "all tasks are small");
console.log("total days:", tasks.reduce((s, t) => s + t.days, 0));
