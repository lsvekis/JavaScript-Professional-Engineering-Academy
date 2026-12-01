// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/board.js")));
const { COLUMNS, COLUMN_NAMES, SAMPLE_BOARD, WIP_LIMIT, addCard, columnOf, counts, moveCard, removeCard } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Which column holds a card", () => {
  same([columnOf(SAMPLE_BOARD, 2), columnOf(SAMPLE_BOARD, 6), columnOf(SAMPLE_BOARD, 99)], ["todo", "done", null]);
});
test("Stage 1: Counts", () => {
  same(counts(SAMPLE_BOARD), {"todo": 3, "doing": 2, "done": 1});
});
test("Stage 2: Adding a card", () => {
  same((() => { const r = addCard(SAMPLE_BOARD, ' Write tests '); return [r.ok, r.board.todo.at(-1), SAMPLE_BOARD.todo.length]; })(), [true, {"id": 7, "title": "Write tests"}, 3]);
});
test("Stage 2: An empty title is refused", () => {
  same(addCard(SAMPLE_BOARD, '  ').error, "Enter a title for the card.");
});
test("Stage 2: Moving right and left", () => {
  same((() => { const a = moveCard(SAMPLE_BOARD, 1, 1); const b = moveCard(SAMPLE_BOARD, 6, -1); return [a.board.doing.map((c) => c.id), a.board.todo.length, b.board.doing.length, SAMPLE_BOARD.doing.length]; })(), [[4, 5, 1], 2, 3, 2]);
});
test("Stage 2: Moves that are refused", () => {
  same((() => { const full = moveCard(SAMPLE_BOARD, 1, 1).board; return [moveCard(full, 2, 1).error, moveCard(SAMPLE_BOARD, 1, -1).error, moveCard(SAMPLE_BOARD, 6, 1).error, moveCard(SAMPLE_BOARD, 42, 1).error]; })(), ["Doing already has 3 cards.", "The card cannot move further.", "The card cannot move further.", "That card does not exist."]);
});
test("Stage 2: Removing a card", () => {
  same(counts(removeCard(SAMPLE_BOARD, 4)), {"todo": 3, "doing": 1, "done": 1});
});
