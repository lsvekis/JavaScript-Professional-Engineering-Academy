// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/questions.js")), require(path.join(__dirname, "../solution/quiz.js")));
const { QUESTIONS, bestStreak, isCorrect, maxScore, nextIndex, percentScore, pointsFor, progressText, resultMessage, streakAfter } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Correct and wrong choices", () => {
  same([isCorrect(1, 1), isCorrect(0, 1)], [true, false]);
});
test("Stage 1: Points with a streak bonus", () => {
  same([pointsFor(true, 0), pointsFor(true, 1), pointsFor(true, 4), pointsFor(false, 3)], [10, 12, 18, 0]);
});
test("Stage 1: The bonus is capped at 10", () => {
  same([pointsFor(true, 5), pointsFor(true, 9)], [20, 20]);
});
test("Stage 1: Streaks grow and reset", () => {
  same([streakAfter(2, true), streakAfter(2, false)], [3, 0]);
});
test("Stage 2: Progress counts from 1", () => {
  same(progressText(1, 5), "Question 2 of 5");
});
test("Stage 2: Best streak", () => {
  same([bestStreak(3, 1), bestStreak(1, 4)], [3, 4]);
});
test("Stage 2: Next index and the end", () => {
  same([nextIndex(0, 5), nextIndex(3, 5), nextIndex(4, 5)], [1, 4, -1]);
});
test("Stage 3: Maximum score for five questions", () => {
  same(maxScore(5), 70);
});
test("Stage 3: Maximum score uses the bonus cap", () => {
  same(maxScore(8), 130);
});
test("Stage 3: Percentages", () => {
  same([percentScore(70, 70), percentScore(22, 70), percentScore(0, 0)], [100, 31, 0]);
});
test("Stage 3: Messages at the boundaries", () => {
  same([90, 89, 70, 50, 49].map(resultMessage), ["Outstanding!", "Great job!", "Great job!", "Good effort.", "Keep practising."]);
});
test("Stage 3: The question data is valid", () => {
  same(QUESTIONS.every((q) => q.answer >= 0 && q.answer < q.options.length), true);
});
