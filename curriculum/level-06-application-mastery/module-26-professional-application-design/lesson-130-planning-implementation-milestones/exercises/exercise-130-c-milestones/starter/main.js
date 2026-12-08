// planMilestones(tasks, capacityDays) where tasks is an array already in dependency order [{ id, days, priority }].
//  - "must" tasks are scheduled first (in their order), then "should", then "could"; a task never goes before its listed dependencies
//    (tasks are already ordered so that keeping the original order within each priority is enough here).
//  - Fill milestone 1 until adding the next task would exceed capacityDays, then start milestone 2, and so on.
//  - Return an array of { milestone, tasks: [ids], days }.
const tasks = [
  { id: "skeleton", days: 3, priority: "must" },
  { id: "booking", days: 4, priority: "must" },
  { id: "reminders", days: 3, priority: "should" },
  { id: "cancel", days: 2, priority: "must" },
  { id: "reports", days: 4, priority: "could" },
  { id: "waitlist", days: 3, priority: "should" }
];
for (const m of planMilestones(tasks, 8)) console.log("M" + m.milestone, m.days + "d", m.tasks.join(", "));
