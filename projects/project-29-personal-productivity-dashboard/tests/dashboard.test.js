// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/dashboard.js")));
const { DAY_NUMBER, DEFAULT_ORDER, DEFAULT_SETTINGS, HOURS, MAX_WATER, QUOTES, SAMPLE_TASKS, WIDGETS, changeWater, hoursBars, mergeSettings, moveWidget, quoteFor, taskSummary, toggleTask, toggleWidget, validOrder, visibleWidgets } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Task summary", () => {
  same([taskSummary(SAMPLE_TASKS), taskSummary([])], ["2 of 5 done", "No tasks today"]);
});
test("Stage 1: Quote of the day", () => {
  same([quoteFor(DAY_NUMBER, QUOTES), quoteFor(46, QUOTES)], ["Small steps every day.", "Done is better than perfect."]);
});
test("Stage 1: Bar sizes", () => {
  same([hoursBars(HOURS).map((b) => b.percent), hoursBars([])], [[60, 100, 50, 80, 20], []]);
});
test("Stage 2: Toggling a widget returns a copy", () => {
  same([toggleWidget(DEFAULT_SETTINGS, 'hours').hours, DEFAULT_SETTINGS.hours], [true, false]);
});
test("Stage 2: Visible widgets in order", () => {
  same(visibleWidgets(DEFAULT_SETTINGS, DEFAULT_ORDER), ["tasks", "water", "quote"]);
});
test("Stage 2: Moving widgets", () => {
  same([moveWidget(DEFAULT_ORDER, 'quote', -1), moveWidget(DEFAULT_ORDER, 'tasks', -1), moveWidget(DEFAULT_ORDER, 'hours', 1), DEFAULT_ORDER[2]], [["tasks", "quote", "water", "hours"], ["tasks", "water", "quote", "hours"], ["tasks", "water", "quote", "hours"], "quote"]);
});
test("Stage 2: Water limits and task ticks", () => {
  same([changeWater(0, -1), changeWater(12, 1), changeWater(3, 1), toggleTask(SAMPLE_TASKS, 1)[1].done, SAMPLE_TASKS[1].done], [0, 12, 4, true, false]);
});
test("Stage 3: Only valid settings are kept", () => {
  same([mergeSettings({ tasks: false, hours: 'yes', extra: true }, DEFAULT_SETTINGS), mergeSettings(null, DEFAULT_SETTINGS)], [{"tasks": false, "water": true, "quote": true, "hours": false}, {"tasks": true, "water": true, "quote": true, "hours": false}]);
});
test("Stage 3: Only a complete order is kept", () => {
  same([validOrder(['hours', 'tasks', 'water', 'quote'], DEFAULT_ORDER), validOrder(['tasks', 'x'], DEFAULT_ORDER), validOrder('tasks', DEFAULT_ORDER)], [["hours", "tasks", "water", "quote"], ["tasks", "water", "quote", "hours"], ["tasks", "water", "quote", "hours"]]);
});
