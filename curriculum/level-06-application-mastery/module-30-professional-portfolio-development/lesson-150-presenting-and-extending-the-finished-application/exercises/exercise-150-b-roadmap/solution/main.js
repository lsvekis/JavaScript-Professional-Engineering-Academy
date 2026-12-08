function planNext(ideas, capacityWeeks) {
  const rice = (i) => (i.reach * i.impact * i.confidence) / i.effort;
  const scheduled = [], deferred = [];
  let weeks = 0;
  for (const i of [...ideas].sort((a, b) => rice(b) - rice(a))) {
    if (weeks + i.effort <= capacityWeeks) { scheduled.push(i.name); weeks += i.effort; }
    else deferred.push(i.name);
  }
  return { scheduled, deferred, weeks };
}
const ideas = [
  { name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 },
  { name: "Payments", reach: 500, impact: 3, confidence: 0.5, effort: 8 },
  { name: "Dark mode", reach: 400, impact: 0.5, confidence: 1, effort: 1 },
  { name: "Email reminders", reach: 450, impact: 1, confidence: 0.9, effort: 2 }
];
console.log(planNext(ideas, 6));
