// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const MAX_ATTEMPTS = 7;
let secret, low, high, used, over;
const $ = (id) => document.querySelector("#" + id);

// Starts a game. Tests pass a known secret; players get a random one.
function startGame(knownSecret) {
  secret = knownSecret ?? randomInt(1, 100);
  low = 1; high = 100; used = 0; over = false;
  $("low").textContent = low; $("high").textContent = high;
  $("attempts").textContent = MAX_ATTEMPTS; $("score").textContent = 0;
  $("feedback").textContent = "Make your first guess."; $("history").innerHTML = ""; $("guess-error").textContent = "";
}

$("guess-form").addEventListener("submit", (event) => {
  event.preventDefault();
  if (over) { $("feedback").textContent = "The game is over. Press New game."; return; }
  const g = parseGuess($("guess").value, 1, 100);
  $("guess-error").textContent = g.ok ? "" : g.error;
  $("guess").setAttribute("aria-invalid", String(!g.ok));
  if (!g.ok) return;
  used++;
  const result = checkGuess(g.value, secret);
  low = narrowLow(low, g.value, result);
  high = narrowHigh(high, g.value, result);
  const status = gameStatus(result, used, MAX_ATTEMPTS);
  const h = hint(g.value, secret);
  $("feedback").textContent = status === "lost" ? "Out of attempts. The number was " + secret + "." : result + (h ? " · " + h : "");
  $("low").textContent = low; $("high").textContent = high;
  $("attempts").textContent = MAX_ATTEMPTS - used;
  $("score").textContent = score(status, used, MAX_ATTEMPTS);
  const li = document.createElement("li"); li.textContent = g.value + ": " + result; $("history").append(li);
  over = status !== "playing";
  $("guess").value = "";
});
$("new-game").addEventListener("click", () => startGame());
startGame();
