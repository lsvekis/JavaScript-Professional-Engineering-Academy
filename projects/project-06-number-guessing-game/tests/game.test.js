// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/game.js")));
const { checkGuess, gameStatus, hint, narrowHigh, narrowLow, parseGuess, randomInt, score } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Guess comparisons", () => {
  same([checkGuess(30, 42), checkGuess(50, 42), checkGuess(42, 42)], ["Too low", "Too high", "Correct!"]);
});
test("Stage 1: Valid guesses", () => {
  same(parseGuess(' 7 ', 1, 100), {"ok": true, "value": 7});
});
test("Stage 1: Invalid guesses", () => {
  same([parseGuess('abc', 1, 100).error, parseGuess('4.5', 1, 100).error, parseGuess('101', 1, 100).error, parseGuess('', 1, 100).ok], ["Enter a whole number.", "Enter a whole number.", "Guess a number from 1 to 100.", false]);
});
test("Stage 1: The range limits are allowed", () => {
  same([parseGuess('1', 1, 100).ok, parseGuess('100', 1, 100).ok], [true, true]);
});
test("Stage 2: Hints by distance", () => {
  same([hint(45, 42), hint(39, 42), hint(52, 42), hint(53, 42), hint(42, 42)], ["Very close", "Very close", "Close", "Far", ""]);
});
test("Stage 2: The range narrows", () => {
  same([narrowLow(1, 30, 'Too low'), narrowHigh(100, 50, 'Too high'), narrowLow(31, 50, 'Too high'), narrowHigh(49, 30, 'Too low')], [31, 49, 31, 49]);
});
test("Stage 2: A careless guess outside the range does not widen it", () => {
  same([narrowLow(40, 10, 'Too low'), narrowHigh(45, 90, 'Too high')], [40, 45]);
});
test("Stage 3: Game status", () => {
  same([gameStatus('Correct!', 7, 7), gameStatus('Too low', 7, 7), gameStatus('Too low', 3, 7)], ["won", "lost", "playing"]);
});
test("Stage 3: Scores reward fewer attempts", () => {
  same([score('won', 1, 7), score('won', 7, 7), score('lost', 7, 7)], [70, 10, 0]);
});
test("Stage 3: randomInt stays in range at its extremes", () => {
  same([randomInt(1, 100, () => 0), randomInt(1, 100, () => 0.9999)], [1, 100]);
});
