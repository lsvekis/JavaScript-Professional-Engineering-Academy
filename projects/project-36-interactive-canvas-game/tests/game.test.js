// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/game.js")));
const { WORLD, caught, createGame, highScores, levelFor, movePlayer, nextSeed, step } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Moving the basket", () => {
  same([movePlayer(createGame(), 1).player.x, movePlayer(createGame(), -20).player.x, movePlayer({ ...createGame(), player: { x: 275, w: 40 } }, 1).player.x, createGame().player.x], [152, 0, 280, 140]);
});
test("Stage 1: Catching", () => {
  same([caught({ x: 150, y: 212, size: 10 }, { x: 140, w: 40 }), caught({ x: 100, y: 212, size: 10 }, { x: 140, w: 40 }), caught({ x: 150, y: 100, size: 10 }, { x: 140, w: 40 })], [true, false, false]);
});
test("Stage 2: Items spawn every 20 ticks from the seed", () => {
  same((() => { let g = createGame(42); for (let i = 0; i < 20; i++) g = step(g); return [g.tick, g.items.length, g.items[0].y, g.items[0].kind, g.items[0].x]; })(), [20, 1, 0, "star", 140]);
});
test("Stage 2: A caught star scores", () => {
  same((() => { const g = step({ ...createGame(), items: [{ kind: 'star', x: 150, y: 208, size: 10 }] }); return [g.score, g.lives, g.items.length]; })(), [1, 3, 0]);
});
test("Stage 2: A rock on the last life ends the game", () => {
  same((() => { const g = step({ ...createGame(), lives: 1, items: [{ kind: 'rock', x: 150, y: 208, size: 10 }] }); return [g.lives, g.over, step(g) === g]; })(), [0, true, true]);
});
test("Stage 3: Levels", () => {
  same([0, 4, 5, 12].map(levelFor), [1, 1, 2, 3]);
});
test("Stage 3: High scores", () => {
  same([highScores([30, 10], 20), highScores([30, 20, 10], 5), highScores([], 7)], [[30, 20, 10], [30, 20, 10], [7]]);
});
