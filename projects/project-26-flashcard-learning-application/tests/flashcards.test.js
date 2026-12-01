// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/flashcards.js")));
const { MAX_BOX, SAMPLE_CARDS, addCard, answerCard, boxCounts, progressLabel, sessionStats, studyOrder } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Study order: lowest box first", () => {
  same([studyOrder(SAMPLE_CARDS).map((c) => c.id), SAMPLE_CARDS[1].id], [[1, 3, 2, 4], 2]);
});
test("Stage 1: Progress text", () => {
  same([progressLabel(0, 4), progressLabel(3, 4), progressLabel(4, 4)], ["Card 1 of 4", "Card 4 of 4", "Finished"]);
});
test("Stage 2: Right answers move up, wrong answers go back to box 1", () => {
  same([answerCard(SAMPLE_CARDS, 2, true)[1].box, answerCard(SAMPLE_CARDS, 4, true)[3].box, answerCard(SAMPLE_CARDS, 2, false)[1].box, SAMPLE_CARDS[1].box], [3, 3, 1, 2]);
});
test("Stage 2: Cards per box", () => {
  same([boxCounts(SAMPLE_CARDS), boxCounts([])], [[2, 1, 1], [0, 0, 0]]);
});
test("Stage 2: Session score", () => {
  same([sessionStats([true, false, true]), sessionStats([])], [{"answered": 3, "correct": 2, "percent": 67}, {"answered": 0, "correct": 0, "percent": 0}]);
});
test("Stage 3: Adding a card", () => {
  same((() => { const r = addCard(SAMPLE_CARDS, ' What is NaN? ', ' Not a Number '); return [r.ok, r.cards.at(-1), SAMPLE_CARDS.length]; })(), [true, {"id": 5, "front": "What is NaN?", "back": "Not a Number", "box": 1}, 4]);
});
test("Stage 3: Both sides are required", () => {
  same([addCard(SAMPLE_CARDS, '', 'x').error, addCard(SAMPLE_CARDS, 'x', '  ').ok], ["Enter both sides of the card.", false]);
});
