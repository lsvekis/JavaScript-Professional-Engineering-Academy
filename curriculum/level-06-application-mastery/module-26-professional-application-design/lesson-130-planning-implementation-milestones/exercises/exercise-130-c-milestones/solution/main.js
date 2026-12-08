function planMilestones(tasks, capacityDays) {
  const rank = { must: 0, should: 1, could: 2 };
  const ordered = [...tasks].sort((a, b) => rank[a.priority] - rank[b.priority]);
  const out = [];
  let current = { milestone: 1, tasks: [], days: 0 };
  for (const t of ordered) {
    if (current.tasks.length && current.days + t.days > capacityDays) { out.push(current); current = { milestone: current.milestone + 1, tasks: [], days: 0 }; }
    current.tasks.push(t.id); current.days += t.days;
  }
  if (current.tasks.length) out.push(current);
  return out;
}
const tasks = [
  { id: "skeleton", days: 3, priority: "must" },
  { id: "booking", days: 4, priority: "must" },
  { id: "reminders", days: 3, priority: "should" },
  { id: "cancel", days: 2, priority: "must" },
  { id: "reports", days: 4, priority: "could" },
  { id: "waitlist", days: 3, priority: "should" }
];
for (const m of planMilestones(tasks, 8)) console.log("M" + m.milestone, m.days + "d", m.tasks.join(", "));
