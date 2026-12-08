// app.js · draws the state on a canvas, runs the animation loop and handles keys and buttons. You write this file.

const $ = (id) => document.querySelector("#" + id);
const ctx = $("stage").getContext("2d");
const SCORES_KEY = "jspa-star-scores";
let game = createGame(42);
let running = false;

// Draws the current state.
function draw() {
  ctx.fillStyle = "#10172a";
  ctx.fillRect(0, 0, WORLD.width, WORLD.height);
  ctx.fillStyle = "#e0a63a";
  ctx.fillRect(game.player.x, WORLD.basketY, game.player.w, 10);
  for (const it of game.items) {
    ctx.fillStyle = it.kind === "star" ? "#ffd84a" : "#8a93a6";
    if (it.kind === "star") {
      ctx.beginPath();
      ctx.arc(it.x + it.size / 2, it.y + it.size / 2, it.size / 2, 0, Math.PI * 2);
      ctx.fill();
    } else {
      ctx.fillRect(it.x, it.y, it.size, it.size);
    }
  }
  $("hud").textContent = "Score " + game.score + " · Lives " + game.lives + " · Level " + levelFor(game.score);
}

// Moves the basket with the keyboard.
function bindKeys() {
  document.addEventListener("keydown", (event) => {
    const dir = { ArrowLeft: -1, a: -1, ArrowRight: 1, d: 1 }[event.key];
    if (!dir || game.over) return;
    event.preventDefault();
    game = movePlayer(game, dir);
    draw();
  });
}

// Advances the game by n frames.
function advance(n = 1) {
  for (let i = 0; i < n && !game.over; i++) game = step(game);
  draw();
  if (game.over) endGame();
}

// The animation loop.
function loop() {
  if (!running) return;
  advance();
  if (running) requestAnimationFrame(loop);
}

// Start / Pause.
function bindStart() {
  $("start").addEventListener("click", () => {
    if (game.over) {
      game = createGame(Date.now() % 100000);
      $("status").textContent = "";
    }
    running = !running;
    $("start").textContent = running ? "Pause" : "Start";
    if (running) requestAnimationFrame(loop);
  });
}

// Ends the game and records the score.
function endGame() {
  running = false;
  const scores = highScores(loadScores(), game.score);
  localStorage.setItem(SCORES_KEY, JSON.stringify(scores));
  $("status").textContent = "Game over. Score " + game.score + ".";
  $("start").textContent = "Play again";
  renderScores();
}

// Saved high scores.
function loadScores() {
  try {
    const s = JSON.parse(localStorage.getItem(SCORES_KEY));
    return Array.isArray(s) && s.every(Number.isFinite) ? s : [];
  } catch (e) {
    return [];
  }
}

// Draws the high score list.
function renderScores() {
  $("scores").replaceChildren(...loadScores().map((s) => Object.assign(document.createElement("li"), { textContent: s + " stars" })));
}

bindKeys();
bindStart();
renderScores();
draw();
