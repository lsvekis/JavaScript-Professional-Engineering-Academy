// planNext(ideas, capacityWeeks): rank by RICE (reach * impact * confidence / effort, highest first),
// then take ideas in that order while their total effort (weeks) fits; skip ones that do not fit and keep going.
// Return { scheduled: [names], deferred: [names], weeks: <used> }.
const ideas = [
  { name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 },
  { name: "Payments", reach: 500, impact: 3, confidence: 0.5, effort: 8 },
  { name: "Dark mode", reach: 400, impact: 0.5, confidence: 1, effort: 1 },
  { name: "Email reminders", reach: 450, impact: 1, confidence: 0.9, effort: 2 }
];
console.log(planNext(ideas, 6));
