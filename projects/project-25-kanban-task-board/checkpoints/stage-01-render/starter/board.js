// board.js · board state. Pure functions over an object of columns.

const COLUMNS = ["todo", "doing", "done"];
const COLUMN_NAMES = { todo: "To do", doing: "Doing", done: "Done" };
const WIP_LIMIT = 3;
const SAMPLE_BOARD = {
  todo: [{ id: 1, title: "Plan the sprint" }, { id: 2, title: "Fix login bug" }, { id: 3, title: "Update README" }],
  doing: [{ id: 4, title: "Design the logo" }, { id: 5, title: "Write release notes" }],
  done: [{ id: 6, title: "Set up the repository" }],
};

// Which column holds a card.
function columnOf(board, id) {
  // TODO (stage 1): the column name that contains the card id, or null
  return null;
}

// Number of cards per column.
function counts(board) {
  // TODO (stage 1): an object { todo: n, doing: n, done: n }
  return { todo: 0, doing: 0, done: 0 };
}

// Adds a card to To do. Returns { ok: true, board } or { ok: false, error }.
function addCard(board, title) {
  // TODO (stage 2): trim; empty → { ok: false, error }; otherwise a new board whose todo has the new card (id = highest id + 1)
  return { ok: false, error: "Not written yet." };
}

// Moves a card one column left (-1) or right (+1).
function moveCard(board, id, direction) {
  // TODO (stage 2): direction -1 (left) or +1 (right); refuse at the ends and when the target is doing and already has WIP_LIMIT cards; build a new board
  return { ok: false, error: "Not written yet." };
}

// Removes a card from whichever column holds it.
function removeCard(board, id) {
  // TODO (stage 2): a new board without the card
  return board;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { COLUMNS, COLUMN_NAMES, WIP_LIMIT, SAMPLE_BOARD, columnOf, counts, addCard, moveCard, removeCard };
}
