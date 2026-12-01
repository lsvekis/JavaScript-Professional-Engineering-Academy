// habits.js · habit state. Dates are 'YYYY-MM-DD' strings and today is passed in, so the tests always give the same answer.

// "Today" is fixed so the examples and tests never change. A real app would use the current date.
const TODAY = "2026-03-10";
const SAMPLE_HABITS = [
  { id: 1, name: "Drink water", days: ["2026-03-07", "2026-03-08", "2026-03-09", "2026-03-10"] },
  { id: 2, name: "Read 20 pages", days: ["2026-03-04", "2026-03-08", "2026-03-09"] },
  { id: 3, name: "Stretch", days: ["2026-03-05"] },
];

// Adds n days to a "YYYY-MM-DD" date. UTC avoids daylight-saving surprises.
function addDays(iso, n) {
  const d = new Date(iso + "T00:00:00Z");
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}

// The last n days, oldest first.
function lastDays(today, n) {
  // TODO (stage 1): an array of n dates ending with today, oldest first (use addDays)
  return [];
}

// Was the habit done on this day?
function isDone(habit, day) {
  // TODO (stage 1): true when the habit's days include day
  return false;
}

// Ticks or unticks one day.
function toggleDay(habits, id, day) {
  // TODO (stage 2): map to a copy; for the habit with this id remove the day if present, otherwise add it and sort
  return habits;
}

// Current streak in days.
function streak(habit, today) {
  // TODO (stage 2): count back day by day from today (or from yesterday when today is not done) while isDone is true
  return 0;
}

// Share of the last n days that are done, as a whole percentage.
function completionRate(habit, today, n) {
  // TODO (stage 2): the rounded percentage of lastDays(today, n) that are done
  return 0;
}

// Number of habits ticked today.
function doneToday(habits, today) {
  // TODO (stage 2): how many habits are done today
  return 0;
}

// Adds a habit. Returns { ok: true, habits } or { ok: false, error }.
function addHabit(habits, name) {
  // TODO (stage 3): trim; refuse empty names and names already used (ignoring capitals); otherwise { ok: true, habits } with { id, name, days: [] }
  return { ok: false, error: "Not written yet." };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { TODAY, SAMPLE_HABITS, addDays, lastDays, isDone, toggleDay, streak, completionRate, doneToday, addHabit };
}
