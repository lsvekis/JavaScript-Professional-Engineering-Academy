// flashcards.js · flashcard state. Pure functions for the study order, Leitner boxes and session scores.

// Sample cards (fictional study set). box 1 = still learning, box 3 = known well.
const SAMPLE_CARDS = [
  { id: 1, front: "What does const prevent?", back: "Reassigning the variable", box: 1 },
  { id: 2, front: "Which method adds to the end of an array?", back: "push", box: 2 },
  { id: 3, front: "What does JSON.stringify return?", back: "A string", box: 1 },
  { id: 4, front: "Which event fires when a form is sent?", back: "submit", box: 3 },
];
const MAX_BOX = 3;

// The order to study the cards in (a copy; the original is not changed).
function studyOrder(cards) {
  // TODO (stage 1): a sorted copy: lower box first, then lower id
  return cards;
}

// Progress text for the current position.
function progressLabel(index, total) {
  // TODO (stage 1): "Card n of total" for index n-1, or "Finished" once index reaches total
  return "";
}

// Records an answer by moving the card between boxes.
function answerCard(cards, id, correct) {
  // TODO (stage 2): map to a copy; right → box + 1 (at most MAX_BOX), wrong → box 1
  return cards;
}

// How many cards are in each box.
function boxCounts(cards) {
  // TODO (stage 2): an array [cards in box 1, box 2, box 3]
  return [0, 0, 0];
}

// Score for the session so far.
function sessionStats(results) {
  // TODO (stage 2): results is an array of true/false; return { answered, correct, percent } with percent rounded (0 when nothing answered)
  return { answered: 0, correct: 0, percent: 0 };
}

// Adds a card. Returns { ok: true, cards } or { ok: false, error }.
function addCard(cards, front, back) {
  // TODO (stage 3): trim both sides; if either is empty return { ok: false, error }; otherwise { ok: true, cards } with the new card in box 1
  return { ok: false, error: "Not written yet." };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SAMPLE_CARDS, MAX_BOX, studyOrder, progressLabel, answerCard, boxCounts, sessionStats, addCard };
}
