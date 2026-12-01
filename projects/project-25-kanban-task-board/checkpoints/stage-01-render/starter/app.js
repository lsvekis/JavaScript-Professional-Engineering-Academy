// app.js · renders the columns and handles adding and moving cards. You write this file.

const STORAGE_KEY = "jspa-board";
const $ = (id) => document.querySelector("#" + id);

// Draws the board from state.
function render() {
  // TODO (stage 1): one <section class="column" aria-labelledby> per column with a heading "To do (3)" and a list of cards; each card has ◀ and ▶ buttons (not on the first/last column) and Delete, all with data-id and data-action
}

// Connects the form and the card buttons.
function bindEvents() {
  // TODO (stage 2): submit adds a card (announce errors); one click listener on #board handles left, right and delete and announces the result
}

// Saves the board.
function saveBoard(b) {
  // TODO (stage 3): save the board as JSON
}

// Loads the board or the sample board.
function loadBoard() {
  // TODO (stage 3): parse safely; the saved value must have all three columns as arrays, otherwise SAMPLE_BOARD
  return SAMPLE_BOARD;
}

function update() {
  saveBoard(board);
  render();
}

let board = loadBoard();
render();
bindEvents();
