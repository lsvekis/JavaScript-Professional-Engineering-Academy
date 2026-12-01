// app.js · shows one card at a time, flips it, records answers and handles the add form. You write this file.

const STORAGE_KEY = "jspa-flashcards";
const $ = (id) => document.querySelector("#" + id);
let order = [];   // card ids for this session
let index = 0;    // position in order
let flipped = false;
let results = []; // true / false per answer

function startSession() {
  order = studyOrder(cards).map((c) => c.id);
  index = 0;
  flipped = false;
  results = [];
  showCard();
  renderStats();
}

// Draws the current card.
function showCard() {
  const card = cards.find((c) => c.id === order[index]);
  $("progress").textContent = progressLabel(index, order.length);
  $("flip").disabled = !card;
  $("flip").setAttribute("aria-pressed", String(flipped));
  $("answers").hidden = !card || !flipped;
  if (!card) {
    $("card-face").textContent = order.length ? "Session complete. Press Restart to study again." : "No cards yet. Add one below.";
    return;
  }
  $("card-face").textContent = flipped ? card.back : card.front;
}

// Connects the flip button.
function bindCard() {
  $("flip").addEventListener("click", () => {
    flipped = !flipped;
    showCard();
  });
}

// Records an answer for the current card and moves on.
function answer(correct) {
  const id = order[index];
  if (id === undefined || !flipped) return;
  cards = answerCard(cards, id, correct);
  results.push(correct);
  saveCards(cards);
  index++;
  flipped = false;
  showCard();
  renderStats();
}

// Draws the box counts and the score.
function renderStats() {
  const [b1, b2, b3] = boxCounts(cards);
  $("boxes").textContent = "Box 1: " + b1 + ", Box 2: " + b2 + ", Box 3: " + b3;
  const s = sessionStats(results);
  $("score").textContent = s.answered ? s.correct + " of " + s.answered + " right (" + s.percent + "%)" : "No answers yet.";
}

// Connects the answer buttons and the keyboard shortcuts.
function bindAnswers() {
  $("right").addEventListener("click", () => answer(true));
  $("wrong").addEventListener("click", () => answer(false));
  document.addEventListener("keydown", (event) => {
    if (event.target.closest && event.target.closest("input, textarea")) return;
    const key = event.key.toLowerCase();
    if (key === "f" && !$("flip").disabled) {
      flipped = !flipped;
      showCard();
    } else if (key === "y") {
      answer(true);
    } else if (key === "n") {
      answer(false);
    }
  });
}

// Connects the add form and the restart button.
function bindAddForm() {
  $("add-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = addCard(cards, $("front").value, $("back").value);
    $("add-error").textContent = r.ok ? "" : r.error;
    $("front").setAttribute("aria-invalid", String(!r.ok && $("front").value.trim() === ""));
    $("back").setAttribute("aria-invalid", String(!r.ok && $("back").value.trim() === ""));
    if (!r.ok) return;
    cards = r.cards;
    $("front").value = "";
    $("back").value = "";
    saveCards(cards);
    startSession();
  });
  $("restart").addEventListener("click", startSession);
}

// Saves the cards (with their boxes).
function saveCards(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}

// Loads the cards, or the samples when nothing valid is saved.
function loadCards() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    const valid = Array.isArray(saved) && saved.length > 0 && saved.every((c) => typeof c.front === "string" && typeof c.back === "string" && c.box >= 1 && c.box <= MAX_BOX);
    return valid ? saved : SAMPLE_CARDS;
  } catch (e) {
    return SAMPLE_CARDS;
  }
}

let cards = loadCards();
bindCard();
bindAnswers();
bindAddForm();
startSession();
