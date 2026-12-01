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
  return COLUMNS.find((c) => board[c].some((card) => card.id === id)) ?? null;
}

// Number of cards per column.
function counts(board) {
  return Object.fromEntries(COLUMNS.map((c) => [c, board[c].length]));
}

// Adds a card to To do. Returns { ok: true, board } or { ok: false, error }.
function addCard(board, title) {
  const clean = title.trim();
  if (clean === "") return { ok: false, error: "Enter a title for the card." };
  const id = Math.max(0, ...COLUMNS.flatMap((c) => board[c].map((card) => card.id))) + 1;
  return { ok: true, board: { ...board, todo: [...board.todo, { id, title: clean }] } };
}

// Moves a card one column left (-1) or right (+1).
function moveCard(board, id, direction) {
  const from = columnOf(board, id);
  if (from === null) return { ok: false, error: "That card does not exist." };
  const to = COLUMNS[COLUMNS.indexOf(from) + direction];
  if (!to) return { ok: false, error: "The card cannot move further." };
  if (to === "doing" && board.doing.length >= WIP_LIMIT) return { ok: false, error: "Doing already has " + WIP_LIMIT + " cards." };
  const card = board[from].find((c) => c.id === id);
  return { ok: true, board: { ...board, [from]: board[from].filter((c) => c.id !== id), [to]: [...board[to], card] }, to };
}

// Removes a card from whichever column holds it.
function removeCard(board, id) {
  return Object.fromEntries(COLUMNS.map((c) => [c, board[c].filter((card) => card.id !== id)]));
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { COLUMNS, COLUMN_NAMES, WIP_LIMIT, SAMPLE_BOARD, columnOf, counts, addCard, moveCard, removeCard };
}
