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
  const byId = new Map(tasks.map((t) => [t.id, t]));
  const state = new Map();
  const stack = [];
  function visit(id) {
    state.set(id, "active");
    stack.push(id);
    for (const d of byId.get(id).deps) {
      if (!byId.has(d)) continue;
      if (state.get(d) === "active") return [...stack.slice(stack.indexOf(d)), d];
      if (!state.has(d)) {
        const found = visit(d);
        if (found) return found;
      }
    }
    stack.pop();
    state.set(id, "done");
    return null;
  }
  for (const t of tasks) {
    if (!state.has(t.id)) {
      const found = visit(t.id);
      if (found) return found;
    }
  }
  return null;
}

// Task ids in an order where every task comes after its dependencies.
function topoSort(tasks) {
  const ids = new Set(tasks.map((t) => t.id));
  for (const t of tasks) for (const d of t.deps) if (!ids.has(d)) throw new Error('Task "' + t.id + '" depends on unknown task "' + d + '".');
  const cycle = findCycle(tasks);
  if (cycle) throw new Error("Dependency cycle: " + cycle.join(" → "));
  const order = [];
  const placed = new Set();
  while (order.length < tasks.length) {
    for (const t of tasks) {
      if (!placed.has(t.id) && t.deps.every((d) => placed.has(d))) {
        order.push(t.id);
        placed.add(t.id);
      }
    }
  }
  return order;
}

// Earliest-start schedule. Days are counted from startIso (day 0).
function schedule(tasks, startIso) {
  const byId = new Map(tasks.map((t) => [t.id, t]));
  const ends = {};
  return topoSort(tasks).map((id) => {
    const t = byId.get(id);
    const start = Math.max(0, ...t.deps.map((d) => ends[d]));
    ends[id] = start + t.days;
    return { id, title: t.title, start, end: ends[id], startDate: addDays(startIso, start), endDate: addDays(startIso, ends[id] - 1) };
  });
}

// Slack per task and the critical path.
function analyzeSchedule(tasks) {
  const rows = schedule(tasks, START);
  const finish = Math.max(0, ...rows.map((r) => r.end));
  const byId = new Map(tasks.map((t) => [t.id, t]));
  const latestStart = {};
  for (const r of [...rows].reverse()) {
    const after = tasks.filter((t) => t.deps.includes(r.id)).map((t) => latestStart[t.id]);
    latestStart[r.id] = Math.min(finish, ...after) - byId.get(r.id).days;
  }
  const slack = Object.fromEntries(rows.map((r) => [r.id, latestStart[r.id] - r.start]));
  return { finish, slack, critical: rows.filter((r) => slack[r.id] === 0).map((r) => r.id) };
}

// The status of one task.
function statusOf(tasks, id) {
  const t = tasks.find((x) => x.id === id);
  if (t.done) return "done";
  return t.deps.every((d) => tasks.find((x) => x.id === d).done) ? "ready" : "blocked";
}

// Progress, weighted by days.
function progress(tasks) {
  const all = tasks.reduce((s, t) => s + t.days, 0);
  const doneDays = tasks.filter((t) => t.done).reduce((s, t) => s + t.days, 0);
  return { done: tasks.filter((t) => t.done).length, total: tasks.length, percent: all ? Math.round((doneDays / all) * 100) : 0 };
}

// Completes or reopens a task (pure). Throws when the order would break.
function toggleDone(tasks, id) {
  const t = tasks.find((x) => x.id === id);
  if (!t.done) {
    const waiting = t.deps.map((d) => tasks.find((x) => x.id === d)).find((d) => !d.done);
    if (waiting) throw new Error("Finish " + waiting.title + " first.");
  } else {
    const after = tasks.find((x) => x.done && x.deps.includes(id));
    if (after) throw new Error("Reopen " + after.title + " first.");
  }
  return tasks.map((x) => (x.id === id ? { ...x, done: !x.done } : x));
}

// Checks a new task before it is added.
function validateNewTask(tasks, draft) {
  const errors = [];
  const title = String(draft.title || "").trim();
  if (!title) errors.push("Give the task a title.");
  else if (tasks.some((t) => t.title.toLowerCase() === title.toLowerCase())) errors.push('A task called "' + title + '" already exists.');
  if (!Number.isInteger(draft.days) || draft.days < 1 || draft.days > 60) errors.push("Days must be a whole number from 1 to 60.");
  for (const d of draft.deps || []) if (!tasks.some((t) => t.id === d)) errors.push('Unknown dependency "' + d + '".');
  return errors;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PLAN, START, addDays, findCycle, topoSort, schedule, analyzeSchedule, statusOf, progress, toggleDone, validateNewTask };
}
