// app.js · draws the state on a canvas, runs the animation loop and handles keys and buttons. You write this file.

const $ = (id) => document.querySelector("#" + id);
const ctx = $("stage").getContext("2d");
const SCORES_KEY = "jspa-star-scores";
let game = createGame(42);
let running = false;

// Draws the current state.
function draw() {
  // TODO (stage 1): clear the canvas, draw the basket at basketY, a yellow circle per star and a grey square per rock, then #hud 'Score s · Lives l · Level n'
}

// Moves the basket with the keyboard.
function bindKeys() {
  // TODO (stage 1): keydown on document: ArrowLeft/a → movePlayer(game, -1), ArrowRight/d → movePlayer(game, 1), then draw() and preventDefault
}

// Advances the game by n frames.
function advance(n = 1) {
  // TODO (stage 2): step n times (stopping when over), draw, and call endGame() when the game is over
}

// The animation loop.
function loop() {
  // TODO (stage 2): if running: advance(), then requestAnimationFrame(loop)
}

// Start / Pause.
function bindStart() {
  // TODO (stage 2): #start toggles running (text Start/Pause); after game over it starts a new game
}

// Ends the game and records the score.
function endGame() {
  // TODO (stage 3): stop; save highScores(loadScores(), score); show 'Game over. Score n.'; renderScores(); button text 'Play again'
}

// Saved high scores.
function loadScores() {
  // TODO (stage 3): parse SCORES_KEY in try/catch; an array of numbers or []
  return [];
}

// Draws the high score list.
function renderScores() {
  // TODO (stage 3): one <li> per saved score
}

bindKeys();
bindStart();
renderScores();
draw();
