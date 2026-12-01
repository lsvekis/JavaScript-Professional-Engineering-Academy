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
  const days = [];
  for (let i = n - 1; i >= 0; i--) days.push(addDays(today, -i));
  return days;
}

// Was the habit done on this day?
function isDone(habit, day) {
  return habit.days.includes(day);
}

// Ticks or unticks one day.
function toggleDay(habits, id, day) {
  return habits.map((h) => {
    if (h.id !== id) return h;
    const days = h.days.includes(day) ? h.days.filter((d) => d !== day) : [...h.days, day].sort();
    return { ...h, days };
  });
}

// Current streak in days.
function streak(habit, today) {
  let day = isDone(habit, today) ? today : addDays(today, -1);
  let count = 0;
  while (isDone(habit, day)) {
    count++;
    day = addDays(day, -1);
  }
  return count;
}

// Share of the last n days that are done, as a whole percentage.
function completionRate(habit, today, n) {
  const done = lastDays(today, n).filter((day) => isDone(habit, day)).length;
  return Math.round((done / n) * 100);
}

// Number of habits ticked today.
function doneToday(habits, today) {
  return habits.filter((h) => isDone(h, today)).length;
}

// Adds a habit. Returns { ok: true, habits } or { ok: false, error }.
function addHabit(habits, name) {
  const clean = name.trim();
  if (clean === "") return { ok: false, error: "Enter a habit name." };
  if (habits.some((h) => h.name.toLowerCase() === clean.toLowerCase())) return { ok: false, error: "You already track that habit." };
  const id = habits.reduce((max, h) => Math.max(max, h.id), 0) + 1;
  return { ok: true, habits: [...habits, { id, name: clean, days: [] }] };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { TODAY, SAMPLE_HABITS, addDays, lastDays, isDone, toggleDay, streak, completionRate, doneToday, addHabit };
}
