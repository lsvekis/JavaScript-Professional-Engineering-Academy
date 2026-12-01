// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/habits.js")));
const { SAMPLE_HABITS, TODAY, addDays, addHabit, completionRate, doneToday, isDone, lastDays, streak, toggleDay } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: The last 7 days", () => {
  same([lastDays(TODAY, 7)[0], lastDays(TODAY, 7).at(-1), lastDays(TODAY, 7).length], ["2026-03-04", "2026-03-10", 7]);
});
test("Stage 1: Across a month end", () => {
  same(lastDays('2026-03-02', 3), ["2026-02-28", "2026-03-01", "2026-03-02"]);
});
test("Stage 1: Done on a day", () => {
  same([isDone(SAMPLE_HABITS[0], TODAY), isDone(SAMPLE_HABITS[2], TODAY)], [true, false]);
});
test("Stage 2: Toggling a day on and off", () => {
  same([toggleDay(SAMPLE_HABITS, 3, '2026-03-10')[2].days, toggleDay(SAMPLE_HABITS, 1, '2026-03-09')[0].days, SAMPLE_HABITS[0].days.length], [["2026-03-05", "2026-03-10"], ["2026-03-07", "2026-03-08", "2026-03-10"], 4]);
});
test("Stage 2: Streaks (a streak survives until today ends)", () => {
  same(SAMPLE_HABITS.map((h) => streak(h, TODAY)), [4, 2, 0]);
});
test("Stage 2: Completion rates", () => {
  same(SAMPLE_HABITS.map((h) => completionRate(h, TODAY, 7)), [57, 43, 14]);
});
test("Stage 2: Done today", () => {
  same(doneToday(SAMPLE_HABITS, TODAY), 1);
});
test("Stage 3: Adding a habit", () => {
  same((() => { const r = addHabit(SAMPLE_HABITS, '  Walk '); return [r.ok, r.habits.at(-1), SAMPLE_HABITS.length]; })(), [true, {"id": 4, "name": "Walk", "days": []}, 3]);
});
test("Stage 3: Empty and duplicate names are refused", () => {
  same([addHabit(SAMPLE_HABITS, ' ').error, addHabit(SAMPLE_HABITS, 'drink WATER').error], ["Enter a habit name.", "You already track that habit."]);
});
