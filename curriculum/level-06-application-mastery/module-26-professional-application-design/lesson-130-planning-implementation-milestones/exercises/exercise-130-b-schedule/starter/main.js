// schedule(tasks) where tasks is [{ id, days, after: [ids] }] in any order (dependencies may come later in the list).
// Return an object id -> { start, finish } where start is the latest finish among dependencies (0 if none)
// and finish = start + days. Throw Error("Unknown dependency: <id>") for a missing dependency.
const tasks = [
  { id: "ui", days: 3, after: ["api"] },
  { id: "api", days: 2, after: ["db", "auth"] },
  { id: "db", days: 1, after: [] },
  { id: "auth", days: 2, after: ["db"] }
];
console.log(JSON.stringify(schedule(tasks)));
