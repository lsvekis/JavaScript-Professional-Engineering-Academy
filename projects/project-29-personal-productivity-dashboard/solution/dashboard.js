// dashboard.js · dashboard state. Pure functions for each widget's data and for the widget settings.

const WIDGETS = { tasks: "Today's tasks", water: "Water", quote: "Quote of the day", hours: "Focus hours" };
const DEFAULT_ORDER = ["tasks", "water", "quote", "hours"];
const DEFAULT_SETTINGS = { tasks: true, water: true, quote: true, hours: false };
const MAX_WATER = 12;
// Fictional sample data. DAY_NUMBER stands in for "today" so the quote is predictable.
const DAY_NUMBER = 45;
const QUOTES = ["Small steps every day.", "Done is better than perfect.", "Focus on one thing at a time."];
const SAMPLE_TASKS = [
  { text: "Reply to Sam", done: true },
  { text: "Draft the report", done: false },
  { text: "Book the dentist", done: true },
  { text: "Tidy the desk", done: false },
  { text: "Plan tomorrow", done: false },
];
const HOURS = [
  { day: "Mon", hours: 3 }, { day: "Tue", hours: 5 }, { day: "Wed", hours: 2.5 }, { day: "Thu", hours: 4 }, { day: "Fri", hours: 1 },
];

// Summary text for the tasks widget.
function taskSummary(tasks) {
  if (tasks.length === 0) return "No tasks today";
  return tasks.filter((t) => t.done).length + " of " + tasks.length + " done";
}

// The quote for a given day.
function quoteFor(dayNumber, quotes) {
  return quotes[dayNumber % quotes.length];
}

// Bar sizes for the focus hours chart.
function hoursBars(entries) {
  const max = Math.max(0, ...entries.map((e) => e.hours));
  return entries.map((e) => ({ day: e.day, hours: e.hours, percent: max ? Math.round((e.hours / max) * 100) : 0 }));
}

// Shows or hides a widget.
function toggleWidget(settings, name) {
  return { ...settings, [name]: !settings[name] };
}

// The widgets to draw, in order.
function visibleWidgets(settings, order) {
  return order.filter((name) => settings[name]);
}

// Moves a widget up or down.
function moveWidget(order, name, dir) {
  const i = order.indexOf(name);
  const j = i + dir;
  if (i === -1 || j < 0 || j >= order.length) return order;
  const copy = [...order];
  [copy[i], copy[j]] = [copy[j], copy[i]];
  return copy;
}

// Changes the water count.
function changeWater(n, delta) {
  return Math.min(MAX_WATER, Math.max(0, n + delta));
}

// Ticks or unticks a task.
function toggleTask(tasks, index) {
  return tasks.map((t, i) => (i === index ? { ...t, done: !t.done } : t));
}

// Keeps only valid saved settings.
function mergeSettings(saved, defaults) {
  const result = { ...defaults };
  if (saved && typeof saved === "object") {
    for (const key of Object.keys(defaults)) {
      if (typeof saved[key] === "boolean") result[key] = saved[key];
    }
  }
  return result;
}

// Keeps the saved order only if it is complete and valid.
function validOrder(saved, defaults) {
  const ok = Array.isArray(saved) && saved.length === defaults.length && defaults.every((name) => saved.includes(name));
  return ok ? [...saved] : [...defaults];
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { WIDGETS, DEFAULT_ORDER, DEFAULT_SETTINGS, MAX_WATER, DAY_NUMBER, QUOTES, SAMPLE_TASKS, HOURS, taskSummary, quoteFor, hoursBars, toggleWidget, visibleWidgets, moveWidget, changeWater, toggleTask, mergeSettings, validOrder };
}
