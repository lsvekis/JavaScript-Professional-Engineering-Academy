// plan.js · project planning: dependency order with cycle detection, an earliest-start schedule, slack and the critical path, task status, progress and safe updates.

// A fictional plan: launching a community website.
const PLAN = [
  {
    "id": "brief",
    "title": "Write the brief",
    "days": 2,
    "owner": "Ana",
    "deps": [],
    "done": false
  },
  {
    "id": "design",
    "title": "Design the pages",
    "days": 4,
    "owner": "Raj",
    "deps": [
      "brief"
    ],
    "done": false
  },
  {
    "id": "content",
    "title": "Write the content",
    "days": 3,
    "owner": "Ana",
    "deps": [
      "brief"
    ],
    "done": false
  },
  {
    "id": "build",
    "title": "Build the site",
    "days": 5,
    "owner": "Raj",
    "deps": [
      "design"
    ],
    "done": false
  },
  {
    "id": "review",
    "title": "Accessibility review",
    "days": 2,
    "owner": "Lee",
    "deps": [
      "build",
      "content"
    ],
    "done": false
  },
  {
    "id": "launch",
    "title": "Launch",
    "days": 1,
    "owner": "Ana",
    "deps": [
      "review"
    ],
    "done": false
  }
];
const START = "2026-03-02";
// Adds days to an ISO date (UTC).
function addDays(iso, n) {
  const d = new Date(iso + "T00:00:00Z");
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}

// Finds a dependency cycle, or returns null.
function findCycle(tasks) {
  // TODO (stage 1): depth-first search from each task along deps, marking tasks active/done; meeting an active task returns the path like ['a', 'b', 'a']; otherwise null (unknown ids are skipped)
  return null;
}

// Task ids in an order where every task comes after its dependencies.
function topoSort(tasks) {
  // TODO (stage 1): throw for unknown deps ('Task "x" depends on unknown task "y".') and cycles ('Dependency cycle: a → b → a'); then repeatedly place, in list order, every task whose deps are placed
  return tasks.map((t) => t.id);
}

// Earliest-start schedule. Days are counted from startIso (day 0).
function schedule(tasks, startIso) {
  // TODO (stage 2): in topoSort order: start = latest end of the deps (0 without deps), end = start + days; dates with addDays (endDate is the last working day: end - 1)
  return [];
}

// Slack per task and the critical path.
function analyzeSchedule(tasks) {
  // TODO (stage 2): finish = latest end; walk the schedule backwards: latest end = earliest latest-start of the tasks that depend on it (or finish); slack = latest start - start; critical = zero-slack ids in schedule order
  return { finish: 0, slack: {}, critical: [] };
}

// The status of one task.
function statusOf(tasks, id) {
  // TODO (stage 3): 'done' when done; 'ready' when every dep is done; otherwise 'blocked'
  return "";
}

// Progress, weighted by days.
function progress(tasks) {
  // TODO (stage 3): { done, total, percent } where percent = done days / all days, rounded
  return { done: 0, total: tasks.length, percent: 0 };
}

// Completes or reopens a task (pure). Throws when the order would break.
function toggleDone(tasks, id) {
  // TODO (stage 3): completing needs every dep done ('Finish <title> first.'); reopening needs no done task depending on it ('Reopen <title> first.'); return new tasks with done flipped
  return tasks;
}

// Checks a new task before it is added.
function validateNewTask(tasks, draft) {
  // TODO (stage 3): messages: 'Give the task a title.', 'Days must be a whole number from 1 to 60.', 'Unknown dependency "x".', 'A task called "<title>" already exists.'
  return [];
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PLAN, START, addDays, findCycle, topoSort, schedule, analyzeSchedule, statusOf, progress, toggleDone, validateNewTask };
}
