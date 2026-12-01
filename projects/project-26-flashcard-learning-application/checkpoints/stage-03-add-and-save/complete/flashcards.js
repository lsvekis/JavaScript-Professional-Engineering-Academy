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
  return [...cards].sort((a, b) => a.box - b.box || a.id - b.id);
}

// Progress text for the current position.
function progressLabel(index, total) {
  return index >= total ? "Finished" : "Card " + (index + 1) + " of " + total;
}

// Records an answer by moving the card between boxes.
function answerCard(cards, id, correct) {
  return cards.map((c) => (c.id === id ? { ...c, box: correct ? Math.min(c.box + 1, MAX_BOX) : 1 } : c));
}

// How many cards are in each box.
function boxCounts(cards) {
  const counts = [0, 0, 0];
  for (const c of cards) counts[c.box - 1]++;
  return counts;
}

// Score for the session so far.
function sessionStats(results) {
  const correct = results.filter(Boolean).length;
  const percent = results.length ? Math.round((correct / results.length) * 100) : 0;
  return { answered: results.length, correct, percent };
}

// Adds a card. Returns { ok: true, cards } or { ok: false, error }.
function addCard(cards, front, back) {
  const f = front.trim();
  const b = back.trim();
  if (f === "" || b === "") return { ok: false, error: "Enter both sides of the card." };
  const id = cards.reduce((max, c) => Math.max(max, c.id), 0) + 1;
  return { ok: true, cards: [...cards, { id, front: f, back: b, box: 1 }] };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SAMPLE_CARDS, MAX_BOX, studyOrder, progressLabel, answerCard, boxCounts, sessionStats, addCard };
}
