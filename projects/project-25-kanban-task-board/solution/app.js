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
  $("card-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = addCard(board, $("card-title").value);
    if (!r.ok) { $("announce").textContent = r.error; return; }
    board = r.board;
    $("card-title").value = "";
    $("announce").textContent = "Card added to To do.";
    update();
  });
  $("board").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-action]");
    if (!b) return;
    const id = Number(b.dataset.id);
    if (b.dataset.action === "delete") {
      board = removeCard(board, id);
      $("announce").textContent = "Card deleted.";
      update();
      return;
    }
    const r = moveCard(board, id, b.dataset.action === "left" ? -1 : 1);
    if (!r.ok) { $("announce").textContent = r.error; return; }
    board = r.board;
    $("announce").textContent = "Moved to " + COLUMN_NAMES[r.to] + ".";
    update();
  });
}

// Saves the board.
function saveBoard(b) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(b));
}

// Loads the board or the sample board.
function loadBoard() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return saved && COLUMNS.every((c) => Array.isArray(saved[c])) ? saved : SAMPLE_BOARD;
  } catch (e) {
    return SAMPLE_BOARD;
  }
}

function update() {
  saveBoard(board);
  render();
}

let board = loadBoard();
render();
bindEvents();
