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
  // TODO (stage 1): show the current card's front (or back when flipped), the progress, the flip button's aria-pressed and the answer buttons; when the session is over show 'Session complete' and disable Flip
}

// Connects the flip button.
function bindCard() {
  // TODO (stage 1): a click on #flip toggles flipped and calls showCard()
}

// Records an answer for the current card and moves on.
function answer(correct) {
  // TODO (stage 2): update cards with answerCard, push the result, save, move to the next card unflipped, then showCard() and renderStats()
}

// Draws the box counts and the score.
function renderStats() {
  // TODO (stage 2): #boxes shows 'Box 1: n, Box 2: n, Box 3: n'; #score shows 'c of a right (p%)' or 'No answers yet.'
}

// Connects the answer buttons and the keyboard shortcuts.
function bindAnswers() {
  // TODO (stage 2): clicks on #right and #wrong call answer(); a keydown listener on document handles f, y and n, but not while typing in an input
}

// Connects the add form and the restart button.
function bindAddForm() {
  // TODO (stage 3): submit: addCard; on error show it and set aria-invalid; on success clear the form, save and startSession(). #restart calls startSession()
}

// Saves the cards (with their boxes).
function saveCards(list) {
  // TODO (stage 3): localStorage.setItem(STORAGE_KEY, JSON.stringify(list))
}

// Loads the cards, or the samples when nothing valid is saved.
function loadCards() {
  // TODO (stage 3): parse inside try/catch; accept only an array of cards with a front, a back and a box from 1 to 3; otherwise SAMPLE_CARDS
  return SAMPLE_CARDS;
}

let cards = loadCards();
bindCard();
bindAnswers();
bindAddForm();
startSession();
