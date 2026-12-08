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
  const x = Math.min(Math.max(state.player.x + dir * 12, 0), WORLD.width - state.player.w);
  return { ...state, player: { ...state.player, x } };
}

// Has the basket caught this item?
function caught(item, player) {
  return item.y + item.size >= WORLD.basketY && item.y <= WORLD.basketY + 10 && item.x + item.size > player.x && item.x < player.x + player.w;
}

// The next state of the game (one frame).
function step(state) {
  if (state.over) return state;
  let { seed, score, lives } = state;
  const tick = state.tick + 1;
  const items = state.items.map((it) => ({ ...it, y: it.y + 2 + levelFor(score) }));
  if (tick % 20 === 0) {
    seed = nextSeed(seed);
    const kind = seed % 4 === 0 ? "rock" : "star";
    seed = nextSeed(seed);
    items.push({ kind, x: seed % (WORLD.width - 10), y: 0, size: 10 });
  }
  const kept = [];
  for (const it of items) {
    if (caught(it, state.player)) {
      if (it.kind === "star") score++;
      else lives--;
    } else if (it.y < WORLD.height) {
      kept.push(it);
    }
  }
  return { ...state, items: kept, score, lives, tick, seed, over: lives <= 0 };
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
