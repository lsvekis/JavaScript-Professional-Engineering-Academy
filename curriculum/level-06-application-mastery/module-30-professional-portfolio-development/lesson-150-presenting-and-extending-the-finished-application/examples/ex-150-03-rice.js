const ideas = [
  { name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 },
  { name: "Payments", reach: 500, impact: 3, confidence: 0.5, effort: 8 },
  { name: "Dark mode", reach: 400, impact: 0.5, confidence: 1, effort: 1 },
  { name: "Instructor app", reach: 15, impact: 3, confidence: 0.8, effort: 6 }
];
const rice = (i) => (i.reach * i.impact * i.confidence) / i.effort;
for (const i of [...ideas].sort((a, b) => rice(b) - rice(a))) console.log(rice(i).toFixed(0).padStart(4), i.name);
