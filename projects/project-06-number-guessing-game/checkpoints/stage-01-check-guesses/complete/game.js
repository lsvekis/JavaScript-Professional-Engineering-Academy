// game.js · game rules. Pure functions: no page access, so they can be tested.

// A random whole number from min to max (inclusive). Provided. rnd can be replaced in tests.
function randomInt(min, max, rnd = Math.random) {
  return min + Math.floor(rnd() * (max - min + 1));
}

// Compares a guess with the secret number.
function checkGuess(guess, secret) {
  if (guess < secret) return "Too low";
  if (guess > secret) return "Too high";
  return "Correct!";
}

// Checks the text typed as a guess.
function parseGuess(text, min, max) {
  const value = Number(text);
  if (text.trim() === "" || !Number.isInteger(value)) return { ok: false, error: "Enter a whole number." };
  if (value < min || value > max) return { ok: false, error: "Guess a number from " + min + " to " + max + "." };
  return { ok: true, value };
}

// How close a wrong guess was.
function hint(guess, secret) {
  // TODO (stage 2): distance within 3 is "Very close", within 10 "Close", otherwise "Far"; "" when correct
  return "";
}

// The lowest number still possible after a guess and its result.
function narrowLow(low, guess, result) {
  // TODO (stage 2): after Too low the lowest possible number is guess + 1; otherwise it stays
  return low;
}

// The highest number still possible after a guess and its result.
function narrowHigh(high, guess, result) {
  // TODO (stage 2): after Too high the highest possible number is guess − 1; otherwise it stays
  return high;
}

// The state of the game after a guess.
function gameStatus(lastResult, attemptsUsed, maxAttempts) {
  // TODO (stage 3): return "won" after Correct!, "lost" when attempts are used up, otherwise "playing"
  return "playing";
}

// Points for a game: fewer attempts score more.
function score(status, attemptsUsed, maxAttempts) {
  // TODO (stage 3): (attempts left + 1) × 10 for a win, 0 otherwise
  return 0;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { randomInt, checkGuess, parseGuess, hint, narrowLow, narrowHigh, gameStatus, score };
}
