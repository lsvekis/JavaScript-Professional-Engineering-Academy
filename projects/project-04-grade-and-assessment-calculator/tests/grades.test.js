// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/grades.js")));
const { courseSoFar, gradePoints, isPassing, letterGrade, neededOnRemaining, parseScore, percentage, weightedPoints } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: 45 out of 50 is 90%", () => {
  same(percentage(45, 50), 90);
});
test("Stage 1: Percentages round to one decimal", () => {
  same(percentage(2, 3), 66.7);
});
test("Stage 1: 90% worth 30% earns 27 points", () => {
  same(weightedPoints(90, 30), 27);
});
test("Stage 1: Course so far from points and completed weight", () => {
  same(courseSoFar(27 + 21, 60), 80);
});
test("Stage 1: No completed weight gives 0, not NaN", () => {
  same(courseSoFar(0, 0), 0);
});
test("Stage 2: Letter boundaries", () => {
  same([90, 89.9, 80, 79.9, 70, 60, 59.9].map(letterGrade), ["A", "B", "B", "C", "C", "D", "F"]);
});
test("Stage 2: Grade points", () => {
  same(['A', 'B', 'C', 'D', 'F', '?'].map(gradePoints), [4, 3, 2, 1, 0, 0]);
});
test("Stage 2: Passing means any letter but F", () => {
  same([isPassing(60), isPassing(59.9)], [true, false]);
});
test("Stage 3: Needed on the final for 80%", () => {
  same(neededOnRemaining(27 + 21, 60, 80), 80);
});
test("Stage 3: Needed rounds to one decimal", () => {
  same(neededOnRemaining(47.4, 60, 80), 81.5);
});
test("Stage 3: An impossible target is -1", () => {
  same(neededOnRemaining(30, 60, 90), -1);
});
test("Stage 3: A reached target needs 0", () => {
  same(neededOnRemaining(85, 90, 80), 0);
});
test("Stage 3: Nothing left to take is -1 unless reached", () => {
  same([neededOnRemaining(70, 100, 80), neededOnRemaining(85, 100, 80)], [-1, 0]);
});
test("Stage 3: Valid scores", () => {
  same(parseScore('50', 50), {"ok": true, "value": 50});
});
test("Stage 3: Invalid scores", () => {
  same([parseScore('', 50).error, parseScore('-1', 50).error, parseScore('55', 50).error], ["Enter a number.", "The score cannot be negative.", "The score cannot be more than the maximum."]);
});
