// app.js · renders the columns and handles adding and moving cards. You write this file.

const STORAGE_KEY = "jspa-board";
const $ = (id) => document.querySelector("#" + id);

// Draws the board from state.
function render() {
  const n = counts(board);
  $("board").innerHTML = "";
  COLUMNS.forEach((col, ci) => {
    const section = document.createElement("section");
    section.className = "column";
    section.setAttribute("aria-labelledby", "h-" + col);
    const h = document.createElement("h2");
    h.id = "h-" + col;
    h.textContent = COLUMN_NAMES[col] + " (" + n[col] + ")";
    section.append(h);
    for (const card of board[col]) {
      const div = document.createElement("div");
      div.className = "card";
      div.dataset.id = card.id;
      const title = document.createElement("div");
      title.textContent = card.title;
      const row = document.createElement("div");
      row.className = "row";
      const actions = [];
      if (ci > 0) actions.push(["left", "◀", "Move " + card.title + " to " + COLUMN_NAMES[COLUMNS[ci - 1]]]);
      if (ci < COLUMNS.length - 1) actions.push(["right", "▶", "Move " + card.title + " to " + COLUMN_NAMES[COLUMNS[ci + 1]]]);
      actions.push(["delete", "Delete", "Delete " + card.title]);
      for (const [action, text, label] of actions) {
        const b = document.createElement("button");
        b.type = "button"; b.className = "secondary"; b.textContent = text;
        b.dataset.action = action; b.dataset.id = card.id; b.setAttribute("aria-label", label);
        row.append(b);
      }
      div.append(title, row);
      section.append(div);
    }
    $("board").append(section);
  });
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
