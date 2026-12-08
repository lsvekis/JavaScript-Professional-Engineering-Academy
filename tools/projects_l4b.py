"""Level 4 projects 36–40 (40 is the Level 4 capstone): canvas, pixels, offline-first storage, classes
with private fields, and a resilient API client. Built with project_kit."""
from project_kit import sec, prompts
from projects_l4a import SCOPE4, PRACTICE_API

SCOPE4B = "Level 4 adds asynchronous code, classes, modules and browser APIs such as canvas, so you write both files. The logic file never touches the page, which is why it can be tested in Node.js."

# ---------------------------------------------------------------- Project 36
P36 = dict(
 number=36, level=4, appTitle="Star Catcher", logicFile="game.js",
 logicIntro="game rules. The whole game is a state object and pure functions that return the next state, so every rule can be tested without a canvas.",
 appIntro="draws the state on a canvas, runs the animation loop and handles keys and buttons. You write this file.",
 summary="An original arcade game on a canvas: move a basket to catch falling stars and dodge rocks. The rules are pure functions over a state object, the loop uses requestAnimationFrame, and high scores are saved.",
 problem="Games look like drawing problems but are mostly state problems. Keeping the rules (movement, spawning, collisions, scoring) in pure functions makes them testable and lets the page do one job: draw the current state and turn keys into actions. A seeded random generator makes every game reproducible.",
 scope=SCOPE4B,
 requirements=["The state holds the player, falling items, score, lives, tick, a random seed and an over flag.", "Arrow keys (or A/D) move the basket 12 px, never off the 320 px world.", "Every 20 ticks a new item appears: a rock one time in four, otherwise a star, at a seeded random x.", "Items fall 2 px per tick plus the level; a caught star scores 1, a caught rock costs a life; at 0 lives the game is over.", "The level is 1 + score ÷ 5 (rounded down).", "Start/Pause runs the loop with requestAnimationFrame; game over shows the score and keeps the top 3 scores."],
 userStories=["As a player, I want the basket to respond instantly to the keys.", "As a player, I want the game to get faster as I score.", "As a developer, I want to replay the same game from a seed to find a bug."],
 acceptance=["ArrowRight moves the basket from x 140 to 152.", "A star landing in the basket shows 'Score 1 · Lives 3 · Level 1'.", "A rock on the last life shows 'Game over. Score 1.' and saves the score."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Canvas, HUD, buttons, high scores."}, {"name": "Rules", "file": "game.js", "role": "State, movement, collisions, step, levels, high scores. Your work."}, {"name": "Loop and drawing", "file": "app.js", "role": "draw, keys, requestAnimationFrame loop, game over. Your work."}],
 flow="Key → game = movePlayer(game, dir) → draw · Frame → game = step(game) → draw → over? endGame : requestAnimationFrame(loop)",
 html='''
<main class="app">
  <h1>Star Catcher</h1>
  <canvas id="stage" width="320" height="240" aria-label="Game area: catch stars, avoid rocks"></canvas>
  <p id="hud" role="status"></p>
  <div class="row">
    <button type="button" id="start">Start</button>
    <span class="small muted">Arrow keys or A/D move the basket.</span>
  </div>
  <p id="status"></p>
  <h2>High scores</h2>
  <ol id="scores"></ol>
</main>
''',
 css="#stage { display: block; width: 100%; max-width: 320px; background: #10172a; border-radius: 8px; }",
 logic=[
  sec(0, "", '''
const WORLD = { width: 320, height: 240, basketY: 220 };
// A tiny seeded random number generator: the same seed always gives the same game.
const nextSeed = (seed) => (seed * 1103515245 + 12345) % 2147483648;
// A new game.
function createGame(seed = 42) {
  return { player: { x: 140, w: 40 }, items: [], score: 0, lives: 3, tick: 0, over: false, seed };
}
'''),
  sec(1, "a copy with player.x moved by dir × 12 and kept between 0 and WORLD.width - player.w", '''
// Moves the basket left (-1) or right (1).
function movePlayer(state, dir) {
  const x = Math.min(Math.max(state.player.x + dir * 12, 0), WORLD.width - state.player.w);
  return { ...state, player: { ...state.player, x } };
}
''', ret="state"),
  sec(1, "true when the item's bottom has reached basketY (but not passed basketY + 10) and it overlaps the basket horizontally", '''
// Has the basket caught this item?
function caught(item, player) {
  return item.y + item.size >= WORLD.basketY && item.y <= WORLD.basketY + 10 && item.x + item.size > player.x && item.x < player.x + player.w;
}
''', ret="false"),
  sec(2, "tick + 1; move items down by 2 + levelFor(score); every 20th tick spawn an item from the seed; resolve catches (star +1 score, rock −1 life); drop items below the world; over when lives <= 0", '''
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
''', ret="state"),
  sec(3, "1 + Math.floor(score / 5)", '''
// The level for a score: faster every 5 points.
function levelFor(score) {
  return 1 + Math.floor(score / 5);
}
''', ret="1"),
  sec(3, "add the score, sort highest first, keep the first max", '''
// The best scores, highest first.
function highScores(list, score, max = 3) {
  return [...list, score].sort((a, b) => b - a).slice(0, max);
}
''', ret="list"),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
const ctx = $("stage").getContext("2d");
const SCORES_KEY = "jspa-star-scores";
let game = createGame(42);
let running = false;
'''),
  sec(1, "clear the canvas, draw the basket at basketY, a yellow circle per star and a grey square per rock, then #hud 'Score s · Lives l · Level n'", '''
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
'''),
  sec(1, "keydown on document: ArrowLeft/a → movePlayer(game, -1), ArrowRight/d → movePlayer(game, 1), then draw() and preventDefault", '''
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
'''),
  sec(2, "step n times (stopping when over), draw, and call endGame() when the game is over", '''
// Advances the game by n frames.
function advance(n = 1) {
  for (let i = 0; i < n && !game.over; i++) game = step(game);
  draw();
  if (game.over) endGame();
}
'''),
  sec(2, "if running: advance(), then requestAnimationFrame(loop)", '''
// The animation loop.
function loop() {
  if (!running) return;
  advance();
  if (running) requestAnimationFrame(loop);
}
'''),
  sec(2, "#start toggles running (text Start/Pause); after game over it starts a new game", '''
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
'''),
  sec(3, "stop; save highScores(loadScores(), score); show 'Game over. Score n.'; renderScores(); button text 'Play again'", '''
// Ends the game and records the score.
function endGame() {
  running = false;
  const scores = highScores(loadScores(), game.score);
  localStorage.setItem(SCORES_KEY, JSON.stringify(scores));
  $("status").textContent = "Game over. Score " + game.score + ".";
  $("start").textContent = "Play again";
  renderScores();
}
'''),
  sec(3, "parse SCORES_KEY in try/catch; an array of numbers or []", '''
// Saved high scores.
function loadScores() {
  try {
    const s = JSON.parse(localStorage.getItem(SCORES_KEY));
    return Array.isArray(s) && s.every(Number.isFinite) ? s : [];
  } catch (e) {
    return [];
  }
}
''', ret="[]"),
  sec(3, "one <li> per saved score", '''
// Draws the high score list.
function renderScores() {
  $("scores").replaceChildren(...loadScores().map((s) => Object.assign(document.createElement("li"), { textContent: s + " stars" })));
}
'''),
  sec(0, "", '''
bindKeys();
bindStart();
renderScores();
draw();
'''),
 ],
 tests=[
  dict(stage=1, name="Moving the basket", kind="value", expr="[movePlayer(createGame(), 1).player.x, movePlayer(createGame(), -20).player.x, movePlayer({ ...createGame(), player: { x: 275, w: 40 } }, 1).player.x, createGame().player.x]", expect=[152, 0, 280, 140]),
  dict(stage=1, name="Catching", kind="value", expr="[caught({ x: 150, y: 212, size: 10 }, { x: 140, w: 40 }), caught({ x: 100, y: 212, size: 10 }, { x: 140, w: 40 }), caught({ x: 150, y: 100, size: 10 }, { x: 140, w: 40 })]", expect=[True, False, False]),
  dict(stage=2, name="Items spawn every 20 ticks from the seed", kind="value", expr="(() => { let g = createGame(42); for (let i = 0; i < 20; i++) g = step(g); return [g.tick, g.items.length, g.items[0].y, g.items[0].kind, g.items[0].x]; })()", expect=[20, 1, 0, "star", 140]),
  dict(stage=2, name="A caught star scores", kind="value", expr="(() => { const g = step({ ...createGame(), items: [{ kind: 'star', x: 150, y: 208, size: 10 }] }); return [g.score, g.lives, g.items.length]; })()", expect=[1, 3, 0]),
  dict(stage=2, name="A rock on the last life ends the game", kind="value", expr="(() => { const g = step({ ...createGame(), lives: 1, items: [{ kind: 'rock', x: 150, y: 208, size: 10 }] }); return [g.lives, g.over, step(g) === g]; })()", expect=[0, True, True]),
  dict(stage=3, name="Levels", kind="value", expr="[0, 4, 5, 12].map(levelFor)", expect=[1, 1, 2, 3]),
  dict(stage=3, name="High scores", kind="value", expr="[highScores([30, 10], 20), highScores([30, 20, 10], 5), highScores([], 7)]", expect=[[30, 20, 10], [30, 20, 10], [7]]),
 ],
 ui=[
  dict(stage=1, name="The arrow keys move the basket", kind="check", code="document.body.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true, cancelable: true })); return game.player.x === 152 && document.querySelector('#hud').textContent === 'Score 0 · Lives 3 · Level 1'", expectText="x 152; 'Score 0 · Lives 3 · Level 1'"),
  dict(stage=2, name="Catching a star updates the score", kind="check", code="game = { ...game, items: [{ kind: 'star', x: game.player.x + 5, y: 205, size: 10 }] }; advance(2); return game.score === 1 && document.querySelector('#hud').textContent === 'Score 1 · Lives 3 · Level 1'", expectText="'Score 1 · Lives 3 · Level 1'"),
  dict(stage=2, name="Start and Pause", kind="check", code="const b = document.querySelector('#start'); b.click(); const started = running && b.textContent === 'Pause'; b.click(); return started && !running && b.textContent === 'Start'", expectText="Pause while running, Start when paused"),
  dict(stage=3, name="Game over records the score", kind="check", code="game = { ...game, lives: 1, items: [{ kind: 'rock', x: game.player.x + 5, y: 208, size: 10 }] }; advance(1); return game.over && document.querySelector('#status').textContent === 'Game over. Score 1.' && localStorage.getItem('jspa-star-scores') === '[1]' && document.querySelectorAll('#scores li').length === 1 && document.querySelector('#start').textContent === 'Play again'", expectText="'Game over. Score 1.', score saved"),
 ],
 stages=[
  dict(n=1, slug="state-and-drawing", title="State, drawing and movement", lessons=["lesson-096", "lesson-073"], goal="Draw the game state on a canvas and move the basket with the keys.", concepts=["state objects", "canvas 2D drawing", "clamping values", "keyboard events"],
       steps=["Read createGame and WORLD.", "Implement movePlayer and caught.", "Implement draw and bindKeys.", "Run the tests and move the basket."]),
  dict(n=2, slug="game-loop", title="The game loop", lessons=["lesson-080", "lesson-096"], goal="Spawn, move and catch items frame by frame.", concepts=["pure step functions", "seeded randomness", "requestAnimationFrame"],
       steps=["Implement step.", "Implement advance, loop and bindStart.", "Press Start and play.", "Run the tests."]),
  dict(n=3, slug="levels-and-scores", title="Levels and high scores", lessons=["lesson-069", "lesson-095"], goal="Speed up as the score grows and keep the best scores.", concepts=["derived values", "sorting and slicing", "localStorage"],
       steps=["Implement levelFor and highScores.", "Implement endGame, loadScores and renderScores.", "Play until the game ends.", "Run all the tests."]),
 ],
 troubleshooting=[("The canvas stays black.", "Call draw() after every change; the canvas only shows what you paint."), ("Holding a key does nothing after Pause.", "Movement works while paused; the loop only runs while running is true."), ("Every game is identical.", "That is the seed. Start a new game with a different seed for variety.")],
 extensions=["Add a power-up that widens the basket for 5 seconds.", "Pause automatically when the page is hidden (visibilitychange).", "Add touch buttons for phones."],
 prompts=prompts("Star Catcher game", "explain why my step function returns a new state instead of changing the old one.", "check my collision test for items that move more than one pixel per frame.", "add a power-up item."),
 sampleData={"scores.json": [12, 9, 4]},
 demo="document.querySelector('#start').click();",
)

# ---------------------------------------------------------------- Project 37
P37 = dict(
 number=37, level=4, appTitle="Image Processing Playground", logicFile="filters.js",
 logicIntro="pixel filters. Each filter takes RGBA bytes and returns new bytes; nothing here touches a canvas.",
 appIntro="paints the images, reads the controls, inspects pixels and draws the histogram. You write this file.",
 summary="Apply grayscale, invert, brightness and threshold filters to an image on a canvas, chain them into a pipeline, inspect single pixels and see a brightness histogram. Works on a generated test image or a picture you choose.",
 problem="Every photo filter is a loop over pixels. Canvas gives you the pixels as a flat array of red, green, blue and alpha bytes. Writing the filters as pure functions over that array makes them easy to test, easy to chain and safe to run on any image size.",
 scope=SCOPE4B,
 requirements=["Pixels are RGBA bytes in a Uint8ClampedArray; filters return a new array and never change their input.", "Grayscale uses luminance 0.299 R + 0.587 G + 0.114 B (rounded); invert flips R, G and B; alpha is kept.", "Brightness adds an amount to R, G and B (clamped 0–255); threshold turns each pixel black or white at a level.", "A pipeline applies a list of steps in order; an unknown filter throws 'Unknown filter: <name>'.", "Clicking the output shows the pixel before and after.", "A histogram counts pixels in four brightness bands (dark, mid-dark, mid-light, light) as percentages."],
 userStories=["As a learner, I want to see how a filter changes the numbers, not only the picture.", "As a user, I want to combine filters.", "As a user, I want to try my own photo."],
 acceptance=["Grayscale turns the top-right pixel (255, 0, 128) into 91, 91, 91.", "Brightness +20 shows 'Pixel (0, 0): 0, 0, 128 → 20, 20, 148'.", "An unknown filter name throws 'Unknown filter: blur'."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Two canvases, controls, pixel inspector, histogram."}, {"name": "Filters", "file": "filters.js", "role": "Pixel filters, pipeline, histogram. Your work."}, {"name": "View and events", "file": "app.js", "role": "Painting, controls, inspector, histogram bars. Your work."}],
 flow="Controls → currentSteps() → applyPipeline(source.data, steps) → paint(output) + renderHistogram · Click → inspectPixel(x, y)",
 html='''
<main class="app wide">
  <h1>Image Processing Playground</h1>
  <div class="cols">
    <figure><canvas id="source" width="64" height="48"></canvas><figcaption>Original</figcaption></figure>
    <figure><canvas id="output" width="64" height="48"></canvas><figcaption>Filtered (click a pixel)</figcaption></figure>
  </div>
  <fieldset>
    <legend>Filters, applied in this order</legend>
    <label><input type="checkbox" id="gray"> Grayscale</label>
    <label><input type="checkbox" id="invert"> Invert</label>
    <label for="bright">Brightness <output id="bright-value">0</output></label>
    <input type="range" id="bright" min="-100" max="100" step="10" value="0">
    <label><input type="checkbox" id="threshold"> Threshold (128)</label>
  </fieldset>
  <div class="field"><label for="file">Use your own image</label><input type="file" id="file" accept="image/*"></div>
  <p id="pixel" role="status" class="muted">Click the filtered image to inspect a pixel.</p>
  <h2>Brightness histogram</h2>
  <div id="histogram" class="bars"></div>
</main>
''',
 css=".app.wide { max-width: 860px; }\n.cols { display: flex; flex-wrap: wrap; gap: 16px; }\nfigure { margin: 0; }\ncanvas { width: 256px; height: 192px; image-rendering: pixelated; border: 1px solid #dde2ea; border-radius: 6px; cursor: crosshair; }\nfieldset { border: 1px solid #dde2ea; border-radius: 8px; display: grid; gap: 6px; margin: 12px 0; }\n.bars { display: grid; gap: 4px; }\n.bars .bar { background: #2f5bd3; color: #fff; padding: 2px 6px; border-radius: 4px; white-space: nowrap; min-width: 2.5em; }",
 logic=[
  sec(0, "", '''
// Pixels are RGBA bytes: [r, g, b, a, r, g, b, a, ...], like ImageData.data.
const luminance = (r, g, b) => Math.round(0.299 * r + 0.587 * g + 0.114 * b);
// A generated test image so the project needs no files: red grows left to right, green top to bottom.
function makeTestImage(width, height) {
  const data = new Uint8ClampedArray(width * height * 4);
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const i = (y * width + x) * 4;
      data[i] = Math.round((x / (width - 1)) * 255);
      data[i + 1] = Math.round((y / (height - 1)) * 255);
      data[i + 2] = 128;
      data[i + 3] = 255;
    }
  }
  return { width, height, data };
}
// The filters a pipeline can use, by name (the strategy pattern).
const FILTERS = {
  grayscale: (data) => grayscale(data),
  invert: (data) => invert(data),
  brightness: (data, amount) => brightness(data, amount),
  threshold: (data, level) => threshold(data, level),
};
'''),
  sec(1, "copy the array; for every pixel set r, g and b to luminance(r, g, b)", '''
// Grayscale copy.
function grayscale(data) {
  const out = new Uint8ClampedArray(data);
  for (let i = 0; i < out.length; i += 4) {
    const v = luminance(out[i], out[i + 1], out[i + 2]);
    out[i] = out[i + 1] = out[i + 2] = v;
  }
  return out;
}
''', ret="new Uint8ClampedArray(data)"),
  sec(1, "copy; r, g, b become 255 minus themselves", '''
// Inverted copy (alpha unchanged).
function invert(data) {
  const out = new Uint8ClampedArray(data);
  for (let i = 0; i < out.length; i += 4) {
    out[i] = 255 - out[i];
    out[i + 1] = 255 - out[i + 1];
    out[i + 2] = 255 - out[i + 2];
  }
  return out;
}
''', ret="new Uint8ClampedArray(data)"),
  sec(1, "reduce over steps: FILTERS[step.name](data, step.amount); throw Error('Unknown filter: <name>') for a missing name", '''
// Applies each step in order. steps: [{ name, amount }].
function applyPipeline(data, steps) {
  return steps.reduce((current, step) => {
    const filter = FILTERS[step.name];
    if (!filter) throw new Error("Unknown filter: " + step.name);
    return filter(current, step.amount);
  }, new Uint8ClampedArray(data));
}
''', ret="new Uint8ClampedArray(data)"),
  sec(2, "copy; add amount to r, g and b (Uint8ClampedArray clamps to 0–255 for you)", '''
// Brighter (or darker for a negative amount).
function brightness(data, amount) {
  const out = new Uint8ClampedArray(data);
  for (let i = 0; i < out.length; i += 4) {
    out[i] += amount;
    out[i + 1] += amount;
    out[i + 2] += amount;
  }
  return out;
}
''', ret="new Uint8ClampedArray(data)"),
  sec(2, "copy; each pixel becomes 255, 255, 255 when its luminance >= level, otherwise 0, 0, 0", '''
// Black and white at a brightness level.
function threshold(data, level = 128) {
  const out = new Uint8ClampedArray(data);
  for (let i = 0; i < out.length; i += 4) {
    const v = luminance(out[i], out[i + 1], out[i + 2]) >= level ? 255 : 0;
    out[i] = out[i + 1] = out[i + 2] = v;
  }
  return out;
}
''', ret="new Uint8ClampedArray(data)"),
  sec(3, "count pixels per band (luminance 0–63, 64–127, 128–191, 192–255) and return whole percentages", '''
// Share of pixels in four brightness bands, as rounded percentages.
function histogram(data) {
  const counts = [0, 0, 0, 0];
  for (let i = 0; i < data.length; i += 4) counts[Math.min(3, Math.floor(luminance(data[i], data[i + 1], data[i + 2]) / 64))]++;
  const total = data.length / 4 || 1;
  return counts.map((c) => Math.round((c / total) * 100));
}
''', ret="[0, 0, 0, 0]"),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
const W = 64;
const H = 48;
const srcCtx = $("source").getContext("2d", { willReadFrequently: true });
const outCtx = $("output").getContext("2d", { willReadFrequently: true });
let source = makeTestImage(W, H);
let output = source.data;
// Paints RGBA bytes onto a canvas.
function paint(ctx, data) {
  ctx.putImageData(new ImageData(new Uint8ClampedArray(data), W, H), 0, 0);
}
// Loads a chosen picture, scaled to 64 × 48 (provided).
$("file").addEventListener("change", async () => {
  const file = $("file").files[0];
  if (!file) return;
  const bitmap = await createImageBitmap(file);
  srcCtx.drawImage(bitmap, 0, 0, W, H);
  source = { width: W, height: H, data: srcCtx.getImageData(0, 0, W, H).data };
  render();
});
'''),
  sec(1, "steps in page order: grayscale, invert, brightness (when not 0, amount = Number(#bright)), threshold (amount 128)", '''
// The pipeline chosen in the controls.
function currentSteps() {
  const steps = [];
  if ($("gray").checked) steps.push({ name: "grayscale" });
  if ($("invert").checked) steps.push({ name: "invert" });
  const amount = Number($("bright").value);
  if (amount !== 0) steps.push({ name: "brightness", amount });
  if ($("threshold").checked) steps.push({ name: "threshold", amount: 128 });
  return steps;
}
'''),
  sec(1, "output = applyPipeline(source.data, currentSteps()); paint both canvases; show the brightness value (+20); renderHistogram()", '''
// Applies the filters and repaints.
function render() {
  output = applyPipeline(source.data, currentSteps());
  paint(srcCtx, source.data);
  paint(outCtx, output);
  const b = Number($("bright").value);
  $("bright-value").textContent = b > 0 ? "+" + b : String(b);
  renderHistogram();
}
'''),
  sec(2, "#pixel: 'Pixel (x, y): r, g, b → r, g, b' from source.data and output", '''
// Shows one pixel before and after.
function inspectPixel(x, y) {
  const i = (y * W + x) * 4;
  const rgb = (d) => [d[i], d[i + 1], d[i + 2]].join(", ");
  $("pixel").textContent = "Pixel (" + x + ", " + y + "): " + rgb(source.data) + " → " + rgb(output);
}
'''),
  sec(2, "a click on #output converts the mouse position to canvas pixels and calls inspectPixel", '''
// Click to inspect.
function bindInspector() {
  $("output").addEventListener("click", (event) => {
    const box = $("output").getBoundingClientRect();
    const x = Math.min(W - 1, Math.floor(((event.clientX - box.left) / box.width) * W));
    const y = Math.min(H - 1, Math.floor(((event.clientY - box.top) / box.height) * H));
    inspectPixel(x, y);
  });
}
'''),
  sec(3, "four .bar divs with width = percent% and text 'Dark 25%', 'Mid-dark …', 'Mid-light …', 'Light …'; #histogram gets an aria-label listing them", '''
// Draws the histogram as labelled bars.
function renderHistogram() {
  const names = ["Dark", "Mid-dark", "Mid-light", "Light"];
  const parts = histogram(output);
  $("histogram").replaceChildren(...parts.map((p, i) => {
    const bar = document.createElement("div");
    bar.className = "bar";
    bar.style.width = Math.max(p, 4) + "%";
    bar.textContent = names[i] + " " + p + "%";
    return bar;
  }));
  $("histogram").setAttribute("aria-label", parts.map((p, i) => names[i] + " " + p + "%").join(", "));
}
'''),
  sec(0, "", '''
for (const id of ["gray", "invert", "bright", "threshold"]) $(id).addEventListener("input", render);
bindInspector();
render();
'''),
 ],
 tests=[
  dict(stage=1, name="Grayscale keeps alpha", kind="value", expr="Array.from(grayscale(new Uint8ClampedArray([255, 0, 0, 255, 0, 0, 255, 128])))", expect=[76, 76, 76, 255, 29, 29, 29, 128]),
  dict(stage=1, name="Invert returns a copy", kind="value", expr="(() => { const d = new Uint8ClampedArray([10, 20, 30, 255]); return [Array.from(invert(d)), Array.from(d)]; })()", expect=[[245, 235, 225, 255], [10, 20, 30, 255]]),
  dict(stage=1, name="A pipeline runs steps in order", kind="value", expr="[Array.from(applyPipeline(new Uint8ClampedArray([255, 0, 0, 255]), [{ name: 'grayscale' }, { name: 'invert' }])), (() => { try { applyPipeline(new Uint8ClampedArray(4), [{ name: 'blur' }]); } catch (e) { return e.message; } })()]", expect=[[179, 179, 179, 255], "Unknown filter: blur"]),
  dict(stage=2, name="Brightness clamps", kind="value", expr="[Array.from(brightness(new Uint8ClampedArray([250, 100, 0, 255]), 10)), Array.from(brightness(new Uint8ClampedArray([250, 100, 0, 255]), -20))]", expect=[[255, 110, 10, 255], [230, 80, 0, 255]]),
  dict(stage=2, name="Threshold", kind="value", expr="Array.from(threshold(new Uint8ClampedArray([200, 200, 200, 255, 10, 10, 10, 255]), 128))", expect=[255, 255, 255, 255, 0, 0, 0, 255]),
  dict(stage=3, name="Histogram bands", kind="value", expr="[histogram(new Uint8ClampedArray([0, 0, 0, 255, 255, 255, 255, 255, 100, 100, 100, 255, 255, 255, 255, 255])), histogram(makeTestImage(64, 48).data)]", expect=[[25, 25, 0, 50], [11, 39, 39, 11]]),
 ],
 ui=[
  dict(stage=1, name="The test image is painted", kind="check", code="const p = document.querySelector('#source').getContext('2d').getImageData(63, 0, 1, 1).data; return [...p].join() === '255,0,128,255'", expectText="top-right pixel 255, 0, 128"),
  dict(stage=1, name="Grayscale changes the output", kind="check", code="const g = document.querySelector('#gray'); g.checked = true; g.dispatchEvent(new Event('input', { bubbles: true })); const p = document.querySelector('#output').getContext('2d').getImageData(63, 0, 1, 1).data; return [...p].join() === '91,91,91,255'", expectText="91, 91, 91"),
  dict(stage=2, name="Inspecting a pixel after brightness", kind="check", code="document.querySelector('#gray').checked = false; const b = document.querySelector('#bright'); b.value = '20'; b.dispatchEvent(new Event('input', { bubbles: true })); inspectPixel(0, 0); return document.querySelector('#pixel').textContent === 'Pixel (0, 0): 0, 0, 128 → 20, 20, 148' && document.querySelector('#bright-value').textContent === '+20'", expectText="'Pixel (0, 0): 0, 0, 128 → 20, 20, 148'"),
  dict(stage=3, name="Histogram bars", kind="check", code="const bars = [...document.querySelectorAll('#histogram .bar')].map((b) => b.textContent); return bars.length === 4 && bars.join('|') === 'Dark 4%|Mid-dark 33%|Mid-light 42%|Light 20%' && document.querySelector('#histogram').getAttribute('aria-label').startsWith('Dark ')", expectText="four labelled bars"),
 ],
 stages=[
  dict(n=1, slug="pixels-and-pipeline", title="Pixels and the pipeline", lessons=["lesson-096", "lesson-094"], goal="Paint the image and apply chained filters.", concepts=["ImageData and RGBA bytes", "Uint8ClampedArray", "filters as a strategy map", "reduce as a pipeline"],
       steps=["Read makeTestImage and FILTERS.", "Implement grayscale, invert and applyPipeline.", "Implement currentSteps and render.", "Run the tests and tick Grayscale."]),
  dict(n=2, slug="more-filters", title="Brightness, threshold and the inspector", lessons=["lesson-096", "lesson-073"], goal="Add two filters and inspect single pixels.", concepts=["clamping", "luminance", "mouse coordinates to pixel coordinates"],
       steps=["Implement brightness and threshold.", "Implement inspectPixel and bindInspector.", "Move the slider and click the image.", "Run the tests."]),
  dict(n=3, slug="histogram", title="Histogram", lessons=["lesson-098", "lesson-141"], goal="Summarize the image's brightness and try your own picture.", concepts=["bucketing values", "accessible bar charts", "createImageBitmap"],
       steps=["Implement histogram.", "Implement renderHistogram.", "Load a photo with the file picker.", "Run all the tests."]),
 ],
 troubleshooting=[("The output is blank.", "putImageData needs an ImageData of exactly 64 × 48 pixels; check W and H."), ("Brightness wraps from 255 to 4.", "Use Uint8ClampedArray, which clamps, not Uint8Array, which wraps."), ("The original changes too.", "Copy first: new Uint8ClampedArray(data).")],
 extensions=["Add a 3 × 3 blur filter (each pixel becomes the average of its neighbours).", "Let the user reorder the pipeline steps.", "Download the filtered image with canvas.toBlob."],
 prompts=prompts("Image Processing Playground", "explain how a flat RGBA array maps to x and y on the canvas.", "check my filters for changing the input array by accident.", "add a blur filter that reads neighbouring pixels."),
 sampleData={"pipeline.json": [{"name": "grayscale"}, {"name": "brightness", "amount": 20}]},
 demo="document.querySelector('#gray').click();",
)

# ---------------------------------------------------------------- Project 38
P38 = dict(
 number=38, level=4, appTitle="Offline-First Notes", logicFile="notes.js",
 logicIntro="offline-first notes. Every change is saved locally first and queued in an outbox; sync sends the queue when the server can be reached.",
 appIntro="draws the notes and the sync status, and handles the form, the connection switch and saving. You write this file.",
 summary="A notes app that never waits for the network: changes are saved locally and queued in an outbox, the queue is compacted, and sync sends it when you are back online, with a clear status at every step.",
 problem="Apps that need the network for every click break on trains, in basements and on bad Wi-Fi. Offline-first apps write to local storage immediately, remember what still has to reach the server, and sync later. The hard parts are keeping the queue small (three edits to one note are one change), reporting honestly what is waiting, and never losing a change when a sync fails.",
 scope=SCOPE4B + " The sync server here is a fake that lives in memory, so you can switch it offline; in a real app it would be an HTTP API.",
 requirements=["Add, edit and delete notes; empty text is refused with 'Write something first.'", "Each change goes into an outbox: { type: 'upsert', note } or { type: 'delete', id }.", "Before sending, compact the outbox to the last change per note.", "Sync sends the compacted changes; success empties the outbox ('Synced 2 changes.'), failure keeps it ('Offline: 2 changes waiting.').", "Turning the connection back on syncs automatically.", "Save the whole state in localStorage and restore it safely."],
 userStories=["As a commuter, I want to write notes with no signal.", "As a user, I want to know which changes have not reached the server.", "As a developer, I want a failed sync to lose nothing."],
 acceptance=["Adding a note while offline and pressing Sync shows 'Offline: 2 changes waiting.'", "Going online shows 'Synced 2 changes.' and '0 waiting'.", "Editing a note three times queues one change."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Form, connection switch, sync status, notes list."}, {"name": "State and sync", "file": "notes.js", "role": "Notes, outbox, compaction, sync, restore. Your work (the fake server is provided)."}, {"name": "View and events", "file": "app.js", "role": "List, status, form, connection, storage. Your work."}],
 flow="Change → state = addNote/editNote/deleteNote(state…) → save locally → render · Sync / online → sync(state, server) → compactOutbox → server.push → outbox cleared or kept",
 html='''
<main class="app">
  <h1>Offline-First Notes</h1>
  <div class="row">
    <label><input type="checkbox" id="online" checked> Connected</label>
    <button type="button" id="sync" class="secondary">Sync now</button>
    <span id="pending" class="badge"></span>
  </div>
  <p id="sync-status" role="status" class="muted"></p>
  <form id="note-form" novalidate>
    <div class="field"><label for="text" id="text-label">New note</label><textarea id="text" rows="2"></textarea></div>
    <p id="note-error" class="error" role="alert"></p>
    <button type="submit" id="save">Add note</button>
  </form>
  <ul id="notes" class="list"></ul>
</main>
''',
 css="#notes li span { flex: 1; white-space: pre-wrap; }",
 logic=[
  sec(0, "", '''
// A fake sync server (provided). It keeps notes in memory and can be switched offline.
function createFakeServer() {
  const notes = new Map();
  return {
    online: true,
    pushes: 0,
    async push(changes) {
      await Promise.resolve();
      if (!this.online) throw new Error("Network unavailable");
      this.pushes++;
      for (const c of changes) {
        if (c.type === "delete") notes.delete(c.id);
        else notes.set(c.note.id, { ...c.note });
      }
      return { accepted: changes.length };
    },
    all() {
      return [...notes.values()];
    },
  };
}
// A new, empty state.
const emptyState = () => ({ notes: [], outbox: [], nextId: 1 });
'''),
  sec(1, "trim; empty → { ok: false, error: 'Write something first.' }; else a note { id: 'n' + nextId, text, updated: now } added to notes and an upsert to the outbox", '''
// Adds a note locally and queues it.
function addNote(state, text, now) {
  const t = text.trim();
  if (t === "") return { ok: false, error: "Write something first." };
  const note = { id: "n" + state.nextId, text: t, updated: now };
  return { ok: true, state: { notes: [...state.notes, note], outbox: [...state.outbox, { type: "upsert", note }], nextId: state.nextId + 1 } };
}
''', ret='{ ok: false, error: "Not written yet." }'),
  sec(1, "remove the note and queue { type: 'delete', id }", '''
// Deletes a note locally and queues the delete.
function deleteNote(state, id) {
  return { ...state, notes: state.notes.filter((n) => n.id !== id), outbox: [...state.outbox, { type: "delete", id }] };
}
''', ret="state"),
  sec(2, "keep only the last change for each note id (the id is c.id for deletes, c.note.id for upserts), in the order of those last changes", '''
// The last change per note: three edits become one upsert.
function compactOutbox(outbox) {
  const last = new Map();
  for (const c of outbox) {
    const id = c.type === "delete" ? c.id : c.note.id;
    last.delete(id);
    last.set(id, c);
  }
  return [...last.values()];
}
''', ret="outbox"),
  sec(2, "empty outbox → 'Everything is synced.'; otherwise push the compacted changes: success → outbox [] and 'Synced n change(s).'; failure → same state and 'Offline: n change(s) waiting.'", '''
// Sends the outbox. Returns { state, message }; a failure keeps every change.
async function sync(state, server) {
  if (state.outbox.length === 0) return { state, message: "Everything is synced." };
  const changes = compactOutbox(state.outbox);
  const n = changes.length + (changes.length === 1 ? " change" : " changes");
  try {
    await server.push(changes);
    return { state: { ...state, outbox: [] }, message: "Synced " + n + "." };
  } catch (e) {
    return { state, message: "Offline: " + n + " waiting." };
  }
}
''', ret='{ state, message: "Not written yet." }'),
  sec(3, "trim; empty → error; otherwise replace the note's text and updated time and queue an upsert; unknown id → { ok: false, error: 'Note not found.' }", '''
// Edits a note locally and queues it.
function editNote(state, id, text, now) {
  const t = text.trim();
  if (t === "") return { ok: false, error: "Write something first." };
  const old = state.notes.find((n) => n.id === id);
  if (!old) return { ok: false, error: "Note not found." };
  const note = { ...old, text: t, updated: now };
  return { ok: true, state: { ...state, notes: state.notes.map((n) => (n.id === id ? note : n)), outbox: [...state.outbox, { type: "upsert", note }] } };
}
''', ret='{ ok: false, error: "Not written yet." }'),
  sec(3, "JSON.parse in try/catch; valid when notes and outbox are arrays and nextId is a positive integer; otherwise emptyState()", '''
// Restores saved state, or a fresh one when the text is missing or broken.
function restore(text) {
  try {
    const s = JSON.parse(text);
    return s && Array.isArray(s.notes) && Array.isArray(s.outbox) && Number.isInteger(s.nextId) && s.nextId > 0 ? s : emptyState();
  } catch (e) {
    return emptyState();
  }
}
''', ret="emptyState()"),
 ],
 app=[
  sec(0, "", '''
const KEY = "jspa-offline-notes";
const $ = (id) => document.querySelector("#" + id);
const server = createFakeServer();
let editing = null; // id of the note being edited
let ready = Promise.resolve();
// Saves locally first, then redraws.
function commit(next) {
  state = next;
  localStorage.setItem(KEY, JSON.stringify(state));
  render();
}
'''),
  sec(1, "one <li> per note: a <span> with the text, an Edit button and a Delete button (data-id); #pending '<n> waiting'", '''
// Draws the notes and the outbox size.
function render() {
  $("notes").replaceChildren(...state.notes.map((n) => {
    const li = document.createElement("li");
    const text = Object.assign(document.createElement("span"), { textContent: n.text });
    const edit = Object.assign(document.createElement("button"), { type: "button", className: "secondary", textContent: "Edit" });
    const del = Object.assign(document.createElement("button"), { type: "button", className: "secondary", textContent: "Delete" });
    edit.dataset.edit = n.id;
    del.dataset.delete = n.id;
    li.append(text, edit, del);
    return li;
  }));
  $("pending").textContent = state.outbox.length + " waiting";
}
'''),
  sec(1, "submit: addNote (or editNote when editing); show errors; on success commit, clear the box and leave edit mode. Clicks on [data-delete] delete; clicks on [data-edit] load the text and switch the button to 'Save changes'", '''
// Connects the form and the list buttons.
function bindNotes() {
  $("note-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = editing ? editNote(state, editing, $("text").value, Date.now()) : addNote(state, $("text").value, Date.now());
    $("note-error").textContent = r.ok ? "" : r.error;
    if (!r.ok) return;
    commit(r.state);
    editing = null;
    $("text").value = "";
    $("save").textContent = "Add note";
    $("text-label").textContent = "New note";
  });
  $("notes").addEventListener("click", (event) => {
    const del = event.target.closest("[data-delete]");
    const edit = event.target.closest("[data-edit]");
    if (del) commit(deleteNote(state, del.dataset.delete));
    if (edit) {
      editing = edit.dataset.edit;
      $("text").value = state.notes.find((n) => n.id === editing).text;
      $("save").textContent = "Save changes";
      $("text-label").textContent = "Edit note";
      $("text").focus();
    }
  });
}
'''),
  sec(2, "await sync(state, server); commit the returned state; show the message in #sync-status", '''
// Syncs and reports the result.
async function runSync() {
  $("sync-status").textContent = "Syncing…";
  const r = await sync(state, server);
  commit(r.state);
  $("sync-status").textContent = r.message;
}
'''),
  sec(2, "#sync click → ready = runSync(); #online change sets server.online and, when it becomes true, ready = runSync()", '''
// Connects Sync now and the connection switch.
function bindSync() {
  $("sync").addEventListener("click", () => {
    ready = runSync();
  });
  $("online").addEventListener("change", () => {
    server.online = $("online").checked;
    if (server.online) ready = runSync();
    else $("sync-status").textContent = "Offline. Changes are saved on this device.";
  });
}
'''),
  sec(0, "", '''
let state = restore(localStorage.getItem(KEY));
bindNotes();
bindSync();
render();
'''),
 ],
 tests=[
  dict(stage=1, name="Adding queues an upsert", kind="value", expr="(() => { const r = addNote(emptyState(), '  Buy milk ', 100); return [r.state.notes, r.state.outbox.map((c) => c.type), r.state.nextId]; })()", expect=[[{"id": "n1", "text": "Buy milk", "updated": 100}], ["upsert"], 2]),
  dict(stage=1, name="Empty notes are refused; deletes are queued", kind="value", expr="(() => { const s = addNote(emptyState(), 'A', 1).state; const d = deleteNote(s, 'n1'); return [addNote(s, '  ', 2).error, d.notes.length, d.outbox.at(-1)]; })()", expect=["Write something first.", 0, {"type": "delete", "id": "n1"}]),
  dict(stage=2, name="Compacting the outbox", kind="value", expr="compactOutbox([{ type: 'upsert', note: { id: 'n1', text: 'a' } }, { type: 'upsert', note: { id: 'n2', text: 'b' } }, { type: 'upsert', note: { id: 'n1', text: 'c' } }, { type: 'delete', id: 'n2' }]).map((c) => c.type + ':' + (c.id || c.note.id + '=' + c.note.text))", expect=["upsert:n1=c", "delete:n2"]),
  dict(stage=2, name="Sync success empties the outbox", kind="value", expr="(async () => { const server = createFakeServer(); let s = addNote(emptyState(), 'A', 1).state; s = addNote(s, 'B', 2).state; const r = await sync(s, server); const again = await sync(r.state, server); return [r.message, r.state.outbox.length, server.all().length, again.message]; })()", expect=["Synced 2 changes.", 0, 2, "Everything is synced."]),
  dict(stage=2, name="Sync failure keeps every change", kind="value", expr="(async () => { const server = createFakeServer(); server.online = false; const s = addNote(emptyState(), 'A', 1).state; const r = await sync(s, server); return [r.message, r.state.outbox.length, server.pushes]; })()", expect=["Offline: 1 change waiting.", 1, 0]),
  dict(stage=3, name="Editing", kind="value", expr="(() => { const s = addNote(emptyState(), 'A', 1).state; const r = editNote(s, 'n1', ' B ', 5); return [r.state.notes[0], r.state.outbox.length, editNote(s, 'n9', 'x', 1).error, editNote(s, 'n1', '', 1).error]; })()", expect=[{"id": "n1", "text": "B", "updated": 5}, 2, "Note not found.", "Write something first."]),
  dict(stage=3, name="Restoring saved state", kind="value", expr="[restore(JSON.stringify({ notes: [], outbox: [], nextId: 4 })).nextId, restore('{oops').nextId, restore(null).notes.length, restore('{\"notes\":5}').nextId]", expect=[4, 1, 0, 1]),
 ],
 ui=[
  dict(stage=1, name="Adding a note", kind="check", code="document.querySelector('#text').value = 'Buy milk'; document.querySelector('#note-form').requestSubmit(); return document.querySelectorAll('#notes li').length === 1 && document.querySelector('#notes li span').textContent === 'Buy milk' && document.querySelector('#pending').textContent === '1 waiting'", expectText="1 note, '1 waiting'"),
  dict(stage=1, name="An empty note is refused", kind="check", code="document.querySelector('#text').value = '   '; document.querySelector('#note-form').requestSubmit(); return document.querySelector('#note-error').textContent === 'Write something first.' && document.querySelectorAll('#notes li').length === 1", expectText="'Write something first.'"),
  dict(stage=2, name="Offline sync keeps the changes", kind="check", code="const on = document.querySelector('#online'); on.checked = false; on.dispatchEvent(new Event('change', { bubbles: true })); document.querySelector('#text').value = 'Call Ana'; document.querySelector('#note-form').requestSubmit(); document.querySelector('#sync').click(); await ready; return document.querySelector('#sync-status').textContent === 'Offline: 2 changes waiting.' && document.querySelector('#pending').textContent === '2 waiting'", expectText="'Offline: 2 changes waiting.'"),
  dict(stage=2, name="Going online syncs automatically", kind="check", code="const on = document.querySelector('#online'); on.checked = true; on.dispatchEvent(new Event('change', { bubbles: true })); await ready; return document.querySelector('#sync-status').textContent === 'Synced 2 changes.' && document.querySelector('#pending').textContent === '0 waiting' && server.all().length === 2", expectText="'Synced 2 changes.', '0 waiting'"),
  dict(stage=3, name="Three edits are one change", kind="check", code="for (const t of ['Buy oat milk', 'Buy oat milk x2', 'Buy oat milk x3']) { document.querySelector('[data-edit=\"n1\"]').click(); document.querySelector('#text').value = t; document.querySelector('#note-form').requestSubmit(); } document.querySelector('#sync').click(); await ready; return document.querySelector('#sync-status').textContent === 'Synced 1 change.' && server.all().find((n) => n.id === 'n1').text === 'Buy oat milk x3' && document.querySelector('#save').textContent === 'Add note'", expectText="'Synced 1 change.'"),
  dict(stage=3, name="State is saved locally", kind="check", code="document.querySelector('[data-delete=\"n2\"]').click(); const saved = restore(localStorage.getItem('jspa-offline-notes')); return saved.notes.length === 1 && saved.outbox.length === 1 && saved.nextId === 3", expectText="1 note, 1 queued delete, nextId 3"),
 ],
 stages=[
  dict(n=1, slug="local-first", title="Local first", lessons=["lesson-069", "lesson-099"], goal="Write every change locally and queue it in an outbox.", concepts=["immutable updates", "an outbox queue", "event delegation"],
       steps=["Read createFakeServer and emptyState.", "Implement addNote and deleteNote.", "Implement render and bindNotes.", "Run the tests."]),
  dict(n=2, slug="sync", title="Sync and compaction", lessons=["lesson-079", "lesson-085", "lesson-099"], goal="Send the queue when online, compacted, and lose nothing when it fails.", concepts=["Map keeps insertion order", "try/catch around await", "online and offline states"],
       steps=["Implement compactOutbox and sync.", "Implement runSync and bindSync.", "Untick Connected, add a note, then reconnect.", "Run the tests."]),
  dict(n=3, slug="edit-and-restore", title="Edit and restore", lessons=["lesson-069", "lesson-121"], goal="Edit notes and restore saved state safely.", concepts=["validating stored data", "edit modes in forms"],
       steps=["Implement editNote and restore.", "Edit a note three times, then sync.", "Run all the tests."]),
 ],
 troubleshooting=[("A failed sync loses changes.", "Only clear the outbox after server.push succeeds."), ("Three edits send three changes.", "Compact the outbox first: keep the last change per note id."), ("The page breaks after editing localStorage by hand.", "restore() must check the shape and fall back to emptyState().")],
 extensions=["Listen for the browser's online and offline events instead of the checkbox.", "Retry a failed sync after 5 seconds.", "Store notes in IndexedDB instead of localStorage."],
 prompts=prompts("Offline-First Notes", "explain why my sync only clears the outbox after the push succeeds.", "check my compactOutbox for a note that is created and deleted while offline.", "replace the fake server with a real HTTP API."),
 sampleData={"state.json": {"notes": [{"id": "n1", "text": "Buy milk", "updated": 100}], "outbox": [], "nextId": 2}},
 demo="document.querySelector('#online').click();",
)

# ---------------------------------------------------------------- Project 39
P39 = dict(
 number=39, level=4, appTitle="Modular Component Library", logicFile="components.js",
 logicIntro="component models. Classes with private fields that hold each component's state and announce changes through an event emitter. No page code.",
 appIntro="connects the models to accessible markup: a switch, tabs and an accordion, mounted from data-component attributes. You write this file.",
 summary="A small, accessible component library: an event emitter, a tabs model and a disclosure group written as classes with private fields, and DOM adapters that mount a switch, tabs and an accordion from HTML attributes.",
 problem="Component libraries separate what a component knows (which tab is selected, which panels are open) from how it looks. Models written as classes with private fields cannot be put into an invalid state from outside, and an event emitter lets the page react to changes. The DOM adapters then add the ARIA roles and keyboard behaviour that make each component accessible.",
 scope=SCOPE4B,
 requirements=["Emitter: on(type, handler) returns an unsubscribe function; emit(type, detail) calls every handler and returns how many ran.", "TabsModel(count, start): private index; select wraps around; next, prev, first, last; emits 'change' { index, previous } only when the index changes; fewer than 1 tab throws RangeError.", "DisclosureGroup(count, { multiple }): toggle(i) opens or closes a panel; single mode closes the others; emits 'toggle' { index, open }.", "Switch: role='switch' with aria-checked.", "Tabs: role=tablist/tab/tabpanel, aria-selected, roving tabindex, ArrowLeft/ArrowRight/Home/End.", "Accordion: buttons with aria-expanded and aria-controls; panels hidden when closed.", "Every component writes to a shared event log."],
 userStories=["As a developer, I want to add a component by writing data-component in HTML.", "As a keyboard user, I want tabs that follow the arrow keys.", "As a maintainer, I want component state that cannot be corrupted from outside."],
 acceptance=["Pressing ArrowLeft on the first tab selects the last tab.", "Opening a second accordion item closes the first.", "Object.keys(new TabsModel(3)) is [] because the state is private."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Markup with data-component attributes and an event log."}, {"name": "Models", "file": "components.js", "role": "Emitter, TabsModel, DisclosureGroup. Your work."}, {"name": "Adapters", "file": "app.js", "role": "mountSwitch, mountTabs, mountAccordion. Your work."}],
 flow="mount(root) → MOUNTERS[data-component](el) → model = new …Model → model.on('change' / 'toggle', render) · Click / key → model.select / toggle → event → render + bus.emit('log')",
 html='''
<main class="app">
  <h1>Component Library</h1>
  <p><button type="button" data-component="switch" role="switch" aria-checked="false" class="switch">Dark mode</button></p>
  <section data-component="tabs" aria-label="Library guide">
    <div role="tablist" aria-label="Guide">
      <button type="button" role="tab">Install</button>
      <button type="button" role="tab">Usage</button>
      <button type="button" role="tab">Theming</button>
    </div>
    <div role="tabpanel"><p>Copy components.js and app.js into your project.</p></div>
    <div role="tabpanel"><p>Add data-component="tabs" to any tab markup.</p></div>
    <div role="tabpanel"><p>Every colour is a CSS custom property.</p></div>
  </section>
  <section data-component="accordion" aria-label="Questions">
    <h2><button type="button">Is it accessible?</button></h2>
    <div><p>Every component follows the ARIA authoring practices.</p></div>
    <h2><button type="button">Does it need a framework?</button></h2>
    <div><p>No. It is plain JavaScript classes.</p></div>
  </section>
  <h2>Event log</h2>
  <ol id="log" aria-live="polite"></ol>
</main>
''',
 css=".switch[aria-checked=\"true\"] { background: #1f7a3a; }\n[role=tablist] { display: flex; gap: 4px; border-bottom: 2px solid #dde2ea; }\n[role=tab] { background: #e7ebf3; color: #1b1f2a; border-radius: 8px 8px 0 0; }\n[role=tab][aria-selected=\"true\"] { background: #2f5bd3; color: #fff; }\n[role=tabpanel] { padding: 8px 4px; }\n[data-component=accordion] h2 { margin: 6px 0 0; }\n[data-component=accordion] h2 button { width: 100%; text-align: left; }",
 logic=[
  sec(1, "a private #handlers Map of type → Set; on adds and returns () => this.off(type, handler); off removes; emit calls each handler with detail and returns the count", '''
// A tiny event emitter with private storage.
class Emitter {
  #handlers = new Map();
  on(type, handler) {
    if (!this.#handlers.has(type)) this.#handlers.set(type, new Set());
    this.#handlers.get(type).add(handler);
    return () => this.off(type, handler);
  }
  off(type, handler) {
    const set = this.#handlers.get(type);
    if (set) set.delete(handler);
  }
  emit(type, detail) {
    const set = this.#handlers.get(type);
    if (!set) return 0;
    for (const handler of [...set]) handler(detail);
    return set.size;
  }
}
'''),
  sec(2, "extends Emitter; private #index and #count; RangeError for count < 1; index/count getters; select(i) wraps, emits 'change' only on a real change and returns true/false; next, prev, first, last", '''
// Which tab is selected. The index cannot be set from outside.
class TabsModel extends Emitter {
  #index;
  #count;
  constructor(count, start = 0) {
    super();
    if (!Number.isInteger(count) || count < 1) throw new RangeError("A tab list needs at least one tab");
    this.#count = count;
    this.#index = Math.min(Math.max(start, 0), count - 1);
  }
  get index() {
    return this.#index;
  }
  get count() {
    return this.#count;
  }
  select(i) {
    const next = ((i % this.#count) + this.#count) % this.#count;
    if (next === this.#index) return false;
    const previous = this.#index;
    this.#index = next;
    this.emit("change", { index: next, previous });
    return true;
  }
  next() {
    return this.select(this.#index + 1);
  }
  prev() {
    return this.select(this.#index - 1);
  }
  first() {
    return this.select(0);
  }
  last() {
    return this.select(this.#count - 1);
  }
}
'''),
  sec(3, "extends Emitter; private #open Set, #count, #multiple; toggle(i) closes the others in single mode, emits 'toggle' { index, open } for every change; isOpen(i); openItems sorted", '''
// Which panels of an accordion are open.
class DisclosureGroup extends Emitter {
  #open = new Set();
  #count;
  #multiple;
  constructor(count, { multiple = false } = {}) {
    super();
    this.#count = count;
    this.#multiple = multiple;
  }
  isOpen(i) {
    return this.#open.has(i);
  }
  get openItems() {
    return [...this.#open].sort((a, b) => a - b);
  }
  toggle(i) {
    if (i < 0 || i >= this.#count) throw new RangeError("No panel " + i);
    if (this.#open.has(i)) {
      this.#open.delete(i);
      this.emit("toggle", { index: i, open: false });
      return;
    }
    if (!this.#multiple) {
      for (const other of this.openItems) {
        this.#open.delete(other);
        this.emit("toggle", { index: other, open: false });
      }
    }
    this.#open.add(i);
    this.emit("toggle", { index: i, open: true });
  }
}
'''),
 ],
 app=[
  sec(0, "", '''
const bus = new Emitter();
// Adds a line to the event log.
function log(text) {
  document.querySelector("#log").append(Object.assign(document.createElement("li"), { textContent: text }));
}
'''),
  sec(1, "bus.on('log', log); a click toggles aria-checked and emits a log line '<label> on' / '<label> off'", '''
// A toggle switch.
function mountSwitch(el) {
  bus.on("log", log);
  el.addEventListener("click", () => {
    const on = el.getAttribute("aria-checked") !== "true";
    el.setAttribute("aria-checked", String(on));
    bus.emit("log", el.textContent + (on ? " on" : " off"));
  });
}
'''),
  sec(2, "model = new TabsModel(tabs.length); give tabs and panels ids and aria links; render sets aria-selected, tabindex 0/-1 and hidden panels; clicks select; ArrowRight/ArrowLeft/Home/End call next/prev/first/last; on change render, focus the tab and log 'Tab: <name>'", '''
// Accessible tabs driven by a TabsModel.
function mountTabs(root, n) {
  const tabs = [...root.querySelectorAll("[role=tab]")];
  const panels = [...root.querySelectorAll("[role=tabpanel]")];
  const model = new TabsModel(tabs.length);
  tabs.forEach((tab, i) => {
    tab.id = "tab-" + n + "-" + i;
    panels[i].id = "panel-" + n + "-" + i;
    tab.setAttribute("aria-controls", panels[i].id);
    panels[i].setAttribute("aria-labelledby", tab.id);
    tab.addEventListener("click", () => model.select(i));
  });
  const render = () => {
    tabs.forEach((tab, i) => {
      tab.setAttribute("aria-selected", String(i === model.index));
      tab.tabIndex = i === model.index ? 0 : -1;
      panels[i].hidden = i !== model.index;
    });
  };
  model.on("change", ({ index }) => {
    render();
    tabs[index].focus();
    bus.emit("log", "Tab: " + tabs[index].textContent);
  });
  root.querySelector("[role=tablist]").addEventListener("keydown", (event) => {
    const action = { ArrowRight: "next", ArrowLeft: "prev", Home: "first", End: "last" }[event.key];
    if (!action) return;
    event.preventDefault();
    model[action]();
  });
  render();
  return model;
}
'''),
  sec(3, "each h2 button controls the div after it: ids, aria-controls, aria-expanded; model = new DisclosureGroup(n, { multiple: root.dataset.multiple === 'true' }); on toggle update the button and panel and log 'Open: <q>' / 'Closed: <q>'", '''
// An accordion driven by a DisclosureGroup.
function mountAccordion(root, n) {
  const buttons = [...root.querySelectorAll("h2 > button")];
  const panels = buttons.map((b) => b.parentElement.nextElementSibling);
  const model = new DisclosureGroup(buttons.length, { multiple: root.dataset.multiple === "true" });
  buttons.forEach((b, i) => {
    panels[i].id = "acc-" + n + "-" + i;
    b.setAttribute("aria-controls", panels[i].id);
    b.setAttribute("aria-expanded", "false");
    panels[i].hidden = true;
    b.addEventListener("click", () => model.toggle(i));
  });
  model.on("toggle", ({ index, open }) => {
    buttons[index].setAttribute("aria-expanded", String(open));
    panels[index].hidden = !open;
    bus.emit("log", (open ? "Open: " : "Closed: ") + buttons[index].textContent);
  });
  return model;
}
'''),
  sec(0, "", '''
// Mounts every [data-component] element. Returns the created models by name.
const MOUNTERS = { switch: mountSwitch, tabs: mountTabs, accordion: mountAccordion };
const mounted = {};
document.querySelectorAll("[data-component]").forEach((el, n) => {
  mounted[el.dataset.component] = MOUNTERS[el.dataset.component](el, n);
});
'''),
 ],
 tests=[
  dict(stage=1, name="on, emit and unsubscribe", kind="value", expr="(() => { const e = new Emitter(); const seen = []; const off = e.on('x', (d) => seen.push(d)); e.on('x', (d) => seen.push(d * 10)); const n = e.emit('x', 1); off(); e.emit('x', 2); return [n, seen, e.emit('nothing')]; })()", expect=[2, [1, 10, 20], 0]),
  dict(stage=2, name="Tabs wrap around and announce changes", kind="value", expr="(() => { const t = new TabsModel(3); const events = []; t.on('change', (d) => events.push(d.previous + '>' + d.index)); t.prev(); t.next(); const same = t.select(0); t.last(); return [t.index, events, same]; })()", expect=[2, ["0>2", "2>0", "0>2"], False]),
  dict(stage=2, name="State is private and validated", kind="value", expr="(() => { const t = new TabsModel(3, 9); let err = ''; try { new TabsModel(0); } catch (e) { err = e.name; } return [Object.keys(t), t.index, t.count, err]; })()", expect=[[], 2, 3, "RangeError"]),
  dict(stage=3, name="Single mode closes the others", kind="value", expr="(() => { const g = new DisclosureGroup(3); const events = []; g.on('toggle', (d) => events.push(d.index + (d.open ? '+' : '-'))); g.toggle(0); g.toggle(2); g.toggle(2); return [g.openItems, events]; })()", expect=[[], ["0+", "0-", "2+", "2-"]]),
  dict(stage=3, name="Multiple mode keeps several open", kind="value", expr="(() => { const g = new DisclosureGroup(3, { multiple: true }); g.toggle(2); g.toggle(0); let err = ''; try { g.toggle(5); } catch (e) { err = e.message; } return [g.openItems, g.isOpen(1), err]; })()", expect=[[0, 2], False, "No panel 5"]),
 ],
 ui=[
  dict(stage=1, name="The switch reports its state", kind="check", code="const s = document.querySelector('[role=switch]'); s.click(); return s.getAttribute('aria-checked') === 'true' && document.querySelector('#log').lastElementChild.textContent === 'Dark mode on'", expectText="aria-checked true; log 'Dark mode on'"),
  dict(stage=2, name="Tabs are wired with ARIA", kind="check", code="const tabs = document.querySelectorAll('[role=tab]'); const panels = document.querySelectorAll('[role=tabpanel]'); return tabs[0].getAttribute('aria-selected') === 'true' && tabs[1].tabIndex === -1 && panels[1].hidden && tabs[0].getAttribute('aria-controls') === panels[0].id && panels[0].getAttribute('aria-labelledby') === tabs[0].id", expectText="aria-selected, roving tabindex, linked panels"),
  dict(stage=2, name="Arrow keys move between tabs", kind="check", code="const list = document.querySelector('[role=tablist]'); const key = (k) => document.activeElement.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true, cancelable: true })); document.querySelector('[role=tab]').focus(); key('ArrowLeft'); const tabs = document.querySelectorAll('[role=tab]'); return tabs[2].getAttribute('aria-selected') === 'true' && !document.querySelectorAll('[role=tabpanel]')[2].hidden && document.querySelector('#log').lastElementChild.textContent === 'Tab: Theming' && list.contains(document.activeElement)", expectText="ArrowLeft from the first tab selects 'Theming'"),
  dict(stage=3, name="Accordion: one panel at a time", kind="check", code="const b = document.querySelectorAll('[data-component=accordion] h2 button'); b[0].click(); b[1].click(); return b[0].getAttribute('aria-expanded') === 'false' && b[1].getAttribute('aria-expanded') === 'true' && document.getElementById(b[1].getAttribute('aria-controls')).hidden === false && mounted.accordion.openItems.join() === '1'", expectText="second open, first closed"),
  dict(stage=3, name="The event log records everything", kind="check", code="return [...document.querySelectorAll('#log li')].map((li) => li.textContent).slice(-3).join('|') === 'Open: Is it accessible?|Closed: Is it accessible?|Open: Does it need a framework?'", expectText="Open, Closed, Open lines"),
 ],
 stages=[
  dict(n=1, slug="emitter", title="An event emitter", lessons=["lesson-087", "lesson-088", "lesson-131"], goal="Write the Emitter class and use it for a switch and the event log.", concepts=["classes", "private fields", "returning an unsubscribe function"],
       steps=["Implement the Emitter class.", "Implement mountSwitch.", "Click the switch and read the log.", "Run the tests."]),
  dict(n=2, slug="tabs", title="Tabs", lessons=["lesson-086", "lesson-087", "lesson-141"], goal="Model tabs with a class and connect it to accessible markup.", concepts=["extends and super", "getters", "roving tabindex", "keyboard patterns"],
       steps=["Implement TabsModel.", "Implement mountTabs.", "Use the arrow keys on the tabs.", "Run the tests."]),
  dict(n=3, slug="accordion", title="Accordion", lessons=["lesson-089", "lesson-094"], goal="Add a disclosure group with single and multiple modes.", concepts=["Set for open items", "options objects", "composition of model and view"],
       steps=["Implement DisclosureGroup.", "Implement mountAccordion.", "Add data-multiple=\"true\" to the accordion and compare.", "Run all the tests."]),
 ],
 troubleshooting=[("this.#index is undefined in a subclass.", "Call super() first in the constructor."), ("Arrow keys do nothing.", "Listen on the tablist and make sure a tab has focus (tabIndex 0 on the selected tab)."), ("A handler runs twice.", "Each mount adds handlers; mount every element once.")],
 extensions=["Add a Dialog component with focus trapping and Escape to close.", "Let a tab list be vertical (ArrowUp/ArrowDown).", "Publish the library as ES modules with import/export."],
 prompts=prompts("Modular Component Library", "explain how private fields protect TabsModel's index.", "check my tabs against the ARIA tabs pattern.", "add a Dialog component that reuses Emitter."),
 sampleData={"components.json": ["switch", "tabs", "accordion"]},
 demo="document.querySelectorAll('[role=tab]')[1].click();",
)

# ---------------------------------------------------------------- Project 40 (Level 4 capstone)
P40 = dict(
 number=40, level=4, appTitle="Multi-Service Data Dashboard", logicFile="dashboard.js", dataFile="practice-api.js", data=PRACTICE_API, dataGlobal=True,
 logicIntro="a resilient API client. Requests with timeouts and typed errors, retries with backoff, a cache with a time limit, and an ApiClient class that combines them and logs every decision.",
 appIntro="draws the products, team, service check and request log. You write this file.",
 summary="The Level 4 capstone: a dashboard built on your own API client. Requests time out, temporary failures are retried with backoff, answers are cached for 30 seconds, and a request log shows whether each answer came from the network, a retry or the cache.",
 problem="Real applications talk to services that are slow, flaky or briefly down. Instead of scattering fetch calls, professional code puts that knowledge in one client: it knows how long to wait, which errors are worth retrying, how long an answer stays fresh, and it records what happened so problems can be diagnosed. This capstone brings together promises, async/await, error handling, classes with private fields and the separation of logic from the page.",
 scope=SCOPE4,
 requirements=["requestJson(path) returns parsed JSON; a non-OK response throws an HttpError with status and the API's message; a timeout throws an error named TimeoutError.", "withRetry retries only timeouts and 5xx errors, up to a limit, waiting delay × 2^(attempt − 1) and reporting each retry.", "createCache(ttl, now) forgets entries older than ttl; the clock is passed in so tests control time.", "ApiClient keeps its cache and log in private fields and logs network, retry, cache and error entries.", "The dashboard shows the products table, stock statistics and the team.", "A service check calls a flaky endpoint and lists every retry; Refresh shows cache hits in the request log."],
 userStories=["As a user, I want the dashboard to ride out a brief outage.", "As a developer, I want one place that decides about timeouts, retries and caching.", "As a support engineer, I want a log that explains where each answer came from."],
 acceptance=["The stats read '6 products · 5 in stock · stock value $674.38'.", "Check service lists two retries and ends with 'Service OK after 3 attempts'.", "After Refresh the log adds 'cache /products' and 'cache /users'.", "A 404 is not retried."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Stats, products table, team, service check, request log."}, {"name": "Data", "file": "practice-api.js", "role": "API_BASE, PRACTICE_DATA and apiFetch. Provided."}, {"name": "Client", "file": "dashboard.js", "role": "HttpError, requestJson, withRetry, createCache, ApiClient, productStats. Your work."}, {"name": "View and events", "file": "app.js", "role": "Rendering, buttons, request log. Your work."}],
 flow="Load → client.getJson(path) → cache? → withRetry(requestJson) → cache.set + log → render · Check → withRetry(flaky, onRetry → list) → result",
 html='''
<main class="app wide">
  <h1>Operations Dashboard</h1>
  <div class="row"><button type="button" id="refresh">Refresh</button><button type="button" id="check" class="secondary">Check service</button></div>
  <p id="error" class="error" role="alert"></p>
  <p id="stats" role="status"></p>
  <div class="table-wrap"><table id="products"><thead><tr><th>Product</th><th>Category</th><th class="num">Price</th><th class="num">Stock</th></tr></thead><tbody></tbody></table></div>
  <h2>Team</h2>
  <p id="team"></p>
  <h2>Service check</h2>
  <p id="service" class="muted">Not checked yet.</p>
  <ul id="retries" class="small"></ul>
  <h2>Request log</h2>
  <ol id="log" class="small"></ol>
</main>
''',
 css=".app.wide { max-width: 860px; }\n.table-wrap { overflow-x: auto; }\n#log li, #retries li { font-family: ui-monospace, monospace; }",
 logic=[
  sec(0, "", '''
// An error that remembers the HTTP status, so callers can decide what to do.
class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.name = "HttpError";
    this.status = status;
  }
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
'''),
  sec(1, "abort after timeoutMs; fetch API_BASE + path; !res.ok → throw new HttpError(status, body.error or 'HTTP <status>'); an AbortError becomes an Error named 'TimeoutError' with 'Timed out after <ms> ms'", '''
// GET JSON from the practice API with a time limit.
async function requestJson(path, { fetchFn = apiFetch, timeoutMs = 2000 } = {}) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetchFn(API_BASE + path, { signal: controller.signal });
    const body = await res.json().catch(() => null);
    if (!res.ok) throw new HttpError(res.status, (body && body.error) || "HTTP " + res.status);
    return body;
  } catch (e) {
    if (e.name === "AbortError") {
      const t = new Error("Timed out after " + timeoutMs + " ms");
      t.name = "TimeoutError";
      throw t;
    }
    throw e;
  } finally {
    clearTimeout(timer);
  }
}
''', ret="null"),
  sec(1, "{ count, inStock (stock > 0), stockValue (sum of price × stock, rounded to cents), byCategory: { category: count } }", '''
// Statistics for the products table.
function productStats(products) {
  const byCategory = {};
  for (const p of products) byCategory[p.category] = (byCategory[p.category] || 0) + 1;
  const value = products.reduce((sum, p) => sum + p.price * p.stock, 0);
  return { count: products.length, inStock: products.filter((p) => p.stock > 0).length, stockValue: Math.round(value * 100) / 100, byCategory };
}
''', ret="{ count: 0, inStock: 0, stockValue: 0, byCategory: {} }"),
  sec(2, "loop: return await task(attempt); on error rethrow unless it is a TimeoutError or status >= 500 and attempts remain; call onRetry({ attempt, error: message, waitMs }) and sleep waitMs = delayMs * 2 ** (attempt - 1)", '''
// Runs task, retrying timeouts and server errors with exponential backoff.
async function withRetry(task, { retries = 2, delayMs = 20, onRetry = () => {} } = {}) {
  for (let attempt = 1; ; attempt++) {
    try {
      return await task(attempt);
    } catch (e) {
      const retryable = e.name === "TimeoutError" || e.status >= 500;
      if (!retryable || attempt > retries) throw e;
      const waitMs = delayMs * 2 ** (attempt - 1);
      onRetry({ attempt, error: e.message, waitMs });
      await sleep(waitMs);
    }
  }
}
''', ret="task(1)"),
  sec(3, "a Map of key → { value, at: now() }; get returns undefined (and deletes) when now() - at > ttlMs; a size getter", '''
// A cache whose entries expire after ttlMs. now() is passed in so tests control time.
function createCache(ttlMs, now = () => Date.now()) {
  const entries = new Map();
  return {
    get(key) {
      const e = entries.get(key);
      if (!e) return undefined;
      if (now() - e.at > ttlMs) {
        entries.delete(key);
        return undefined;
      }
      return e.value;
    },
    set(key, value) {
      entries.set(key, { value, at: now() });
    },
    get size() {
      return entries.size;
    },
  };
}
''', ret="{ get: () => undefined, set: () => {}, size: 0 }"),
  sec(3, "private #cache, #log and #options; getJson(path): cache hit → log 'cache'; otherwise withRetry(requestJson) logging each 'retry', then cache and log 'network'; failures log 'error' and rethrow; log getter returns copies", '''
// The client the dashboard uses: timeouts, retries, caching and a log, in one place.
class ApiClient {
  #cache;
  #log = [];
  #options;
  constructor({ fetchFn = apiFetch, ttlMs = 30000, now = () => Date.now(), retries = 2, delayMs = 20, timeoutMs = 2000 } = {}) {
    this.#cache = createCache(ttlMs, now);
    this.#options = { fetchFn, retries, delayMs, timeoutMs };
  }
  async getJson(path) {
    const cached = this.#cache.get(path);
    if (cached !== undefined) {
      this.#log.push({ path, source: "cache" });
      return cached;
    }
    const { fetchFn, retries, delayMs, timeoutMs } = this.#options;
    try {
      const data = await withRetry(() => requestJson(path, { fetchFn, timeoutMs }), {
        retries,
        delayMs,
        onRetry: (r) => this.#log.push({ path, source: "retry", detail: r.error }),
      });
      this.#cache.set(path, data);
      this.#log.push({ path, source: "network" });
      return data;
    } catch (e) {
      this.#log.push({ path, source: "error", detail: e.message });
      throw e;
    }
  }
  get log() {
    return this.#log.map((e) => ({ ...e }));
  }
}
'''),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
const td = (text, cls) => Object.assign(document.createElement("td"), { textContent: text, className: cls || "" });
'''),
  sec(1, "rows of name, category, $price (2 decimals) and stock; #stats 'n products · n in stock · stock value $x.xx'", '''
// Draws the products table and the statistics.
function renderProducts(products) {
  $("products").tBodies[0].replaceChildren(...products.map((p) => {
    const tr = document.createElement("tr");
    tr.append(td(p.name), td(p.category), td("$" + p.price.toFixed(2), "num"), td(String(p.stock), "num"));
    return tr;
  }));
  const s = productStats(products);
  $("stats").textContent = s.count + " products · " + s.inStock + " in stock · stock value $" + s.stockValue.toFixed(2);
}
'''),
  sec(1, "await client.getJson for /products and /users; render both; #team '3 people: Ada Park (admin), …'; show errors in #error; finally renderLog()", '''
// Loads everything through the client.
async function loadDashboard() {
  $("error").textContent = "";
  try {
    const products = await client.getJson("/products");
    const users = await client.getJson("/users");
    renderProducts(products);
    $("team").textContent = users.length + " people: " + users.map((u) => u.name + " (" + u.role + ")").join(", ");
  } catch (e) {
    $("error").textContent = "Could not load the dashboard: " + e.message;
  } finally {
    renderLog();
  }
}
'''),
  sec(2, "clear #retries; withRetry(() => requestJson('/flaky?key=service&fails=2')) adding 'Attempt n failed: <error>. Retrying in <ms> ms.' per retry; then 'Service OK after <attempt> attempts' or 'Service down: <message>'", '''
// Checks a flaky service and shows each retry.
async function checkService() {
  $("retries").replaceChildren();
  $("service").textContent = "Checking…";
  try {
    const r = await withRetry(() => requestJson("/flaky?key=service&fails=2"), {
      onRetry: ({ attempt, error, waitMs }) => $("retries").append(Object.assign(document.createElement("li"), { textContent: "Attempt " + attempt + " failed: " + error + ". Retrying in " + waitMs + " ms." })),
    });
    $("service").textContent = "Service OK after " + r.attempt + " attempts";
    $("service").className = "ok";
  } catch (e) {
    $("service").textContent = "Service down: " + e.message;
    $("service").className = "bad";
  }
}
'''),
  sec(3, "return new ApiClient({ ttlMs: 30000 })", '''
// The client for this page.
function createClient() {
  return new ApiClient({ ttlMs: 30000 });
}
''', ret="{ getJson: (path) => requestJson(path), log: [] }"),
  sec(3, "one <li> per client.log entry: '<source> <path>' plus ' (<detail>)' when there is one", '''
// Draws the request log.
function renderLog() {
  $("log").replaceChildren(...client.log.map((e) => Object.assign(document.createElement("li"), { textContent: e.source + " " + e.path + (e.detail ? " (" + e.detail + ")" : "") })));
}
'''),
  sec(0, "", '''
const client = createClient();
let ready = loadDashboard();
$("refresh").addEventListener("click", () => {
  ready = loadDashboard();
});
$("check").addEventListener("click", () => {
  ready = checkService();
});
'''),
 ],
 tests=[
  dict(stage=1, name="requestJson reads JSON", kind="value", expr="(await requestJson('/users')).map((u) => u.role)", expect=["admin", "editor", "viewer"]),
  dict(stage=1, name="Typed errors: HTTP and timeout", kind="value", expr="[await requestJson('/users/9').catch((e) => [e.name, e.status, e.message]), await requestJson('/slow?ms=1500', { timeoutMs: 50 }).catch((e) => [e.name, e.message])]", expect=[["HttpError", 404, "User 9 not found"], ["TimeoutError", "Timed out after 50 ms"]]),
  dict(stage=1, name="Product statistics", kind="value", expr="productStats(PRACTICE_DATA.products)", expect={"count": 6, "inStock": 5, "stockValue": 674.38, "byCategory": {"home": 2, "office": 2, "outdoor": 2}}),
  dict(stage=2, name="Retrying a flaky service", kind="value", expr="(async () => { const seen = []; const r = await withRetry(() => requestJson('/flaky?key=t1&fails=2'), { delayMs: 1, onRetry: (x) => seen.push(x.attempt + ':' + x.waitMs) }); return [r.attempt, seen]; })()", expect=[3, ["1:1", "2:2"]]),
  dict(stage=2, name="Giving up, and not retrying a 404", kind="value", expr="(async () => { let calls = 0; const a = await withRetry(() => { calls++; return requestJson('/flaky?key=t2&fails=5'); }, { delayMs: 1 }).catch((e) => e.status); const first = calls; calls = 0; const b = await withRetry(() => { calls++; return requestJson('/users/9'); }, { delayMs: 1 }).catch((e) => e.status); return [a, first, b, calls]; })()", expect=[503, 3, 404, 1]),
  dict(stage=3, name="The cache expires", kind="value", expr="(() => { let t = 0; const c = createCache(100, () => t); c.set('a', 1); t = 50; const fresh = c.get('a'); t = 151; return [fresh, c.get('a') === undefined, c.size]; })()", expect=[1, True, 0]),
  dict(stage=3, name="ApiClient logs network, cache and retries", kind="value", expr="(async () => { const c = new ApiClient({ now: () => 0, delayMs: 1 }); await c.getJson('/users'); await c.getJson('/users'); await c.getJson('/flaky?key=t3&fails=1'); await c.getJson('/users/9').catch(() => {}); return [c.log.map((e) => e.source), Object.keys(c)]; })()", expect=[["network", "cache", "retry", "network", "error"], []]),
 ],
 ui=[
  dict(stage=1, name="Products, stats and team", kind="check", code="await ready; return document.querySelectorAll('#products tbody tr').length === 6 && document.querySelector('#stats').textContent === '6 products · 5 in stock · stock value $674.38' && document.querySelector('#team').textContent === '3 people: Ada Park (admin), Ben Ito (editor), Cy Moreau (viewer)'", expectText="6 rows, stats line, team line"),
  dict(stage=2, name="The service check retries", kind="check", code="await ready; document.querySelector('#check').click(); await ready; const items = [...document.querySelectorAll('#retries li')].map((li) => li.textContent); return document.querySelector('#service').textContent === 'Service OK after 3 attempts' && items.length === 2 && items[1] === 'Attempt 2 failed: Temporarily unavailable, try again. Retrying in 40 ms.'", expectText="two retries, 'Service OK after 3 attempts'"),
  dict(stage=3, name="Refresh is served from the cache", kind="check", code="await ready; document.querySelector('#refresh').click(); await ready; const log = [...document.querySelectorAll('#log li')].map((li) => li.textContent); return log.join('|') === 'network /products|network /users|cache /products|cache /users'", expectText="network, network, cache, cache"),
 ],
 stages=[
  dict(n=1, slug="typed-requests", title="Typed requests", lessons=["lesson-082", "lesson-085", "lesson-087"], goal="Fetch with a timeout, turn failures into typed errors and show the dashboard.", concepts=["custom Error classes", "AbortController timeouts", "statistics with reduce"],
       steps=["Read HttpError and the practice API.", "Implement requestJson and productStats.", "Implement renderProducts and loadDashboard.", "Run the tests."]),
  dict(n=2, slug="retries", title="Retries with backoff", lessons=["lesson-085", "lesson-079"], goal="Retry only the failures that might succeed next time, and show each attempt.", concepts=["retryable versus permanent errors", "exponential backoff", "callbacks for progress"],
       steps=["Implement withRetry.", "Implement checkService.", "Press Check service.", "Run the tests."]),
  dict(n=3, slug="client-and-cache", title="The client and its cache", lessons=["lesson-088", "lesson-094", "lesson-095"], goal="Combine everything in an ApiClient with a cache and a log.", concepts=["private fields", "injecting a clock", "composition", "observability"],
       steps=["Implement createCache and ApiClient.", "Implement createClient and renderLog.", "Press Refresh and read the log.", "Run all the tests."]),
 ],
 troubleshooting=[("A 404 is retried three times.", "Retry only TimeoutError and status >= 500; a missing resource will still be missing."), ("The cache never expires in tests.", "Pass a now() function and move the fake clock forward."), ("The log can be changed from outside.", "Return copies from the log getter; keep the array in a private field.")],
 extensions=["Add a circuit breaker: after three failures, stop calling a service for 10 seconds.", "Show how old each cached answer is.", "Let the user choose the cache time."],
 prompts=prompts("Multi-Service Data Dashboard", "explain which errors my withRetry should retry and why.", "review my ApiClient for state that leaks out of its private fields.", "add a circuit breaker to ApiClient."),
 sampleData={"client-options.json": {"ttlMs": 30000, "retries": 2, "delayMs": 20, "timeoutMs": 2000}},
 demo="document.querySelector('#check').click();",
)
