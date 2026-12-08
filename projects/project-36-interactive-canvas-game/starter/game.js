// game.js · game rules. The whole game is a state object and pure functions that return the next state, so every rule can be tested without a canvas.

const WORLD = { width: 320, height: 240, basketY: 220 };
// A tiny seeded random number generator: the same seed always gives the same game.
const nextSeed = (seed) => (seed * 1103515245 + 12345) % 2147483648;
// A new game.
function createGame(seed = 42) {
  return { player: { x: 140, w: 40 }, items: [], score: 0, lives: 3, tick: 0, over: false, seed };
}

// Moves the basket left (-1) or right (1).
function movePlayer(state, dir) {
  // TODO (stage 1): a copy with player.x moved by dir × 12 and kept between 0 and WORLD.width - player.w
  return state;
}

// Has the basket caught this item?
function caught(item, player) {
  // TODO (stage 1): true when the item's bottom has reached basketY (but not passed basketY + 10) and it overlaps the basket horizontally
  return false;
}

// The next state of the game (one frame).
function step(state) {
  // TODO (stage 2): tick + 1; move items down by 2 + levelFor(score); every 20th tick spawn an item from the seed; resolve catches (star +1 score, rock −1 life); drop items below the world; over when lives <= 0
  return state;
}

// The level for a score: faster every 5 points.
function levelFor(score) {
  // TODO (stage 3): 1 + Math.floor(score / 5)
  return 1;
}

// The best scores, highest first.
function highScores(list, score, max = 3) {
  // TODO (stage 3): add the score, sort highest first, keep the first max
  return list;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { WORLD, nextSeed, createGame, movePlayer, caught, step, levelFor, highScores };
}
