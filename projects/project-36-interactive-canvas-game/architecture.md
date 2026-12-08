# Interactive Canvas Game: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Canvas, HUD, buttons, high scores. |
| Rules | `game.js` | State, movement, collisions, step, levels, high scores. Your work. |
| Loop and drawing | `app.js` | draw, keys, requestAnimationFrame loop, game over. Your work. |

## Data flow

```text
Key → game = movePlayer(game, dir) → draw · Frame → game = step(game) → draw → over? endGame : requestAnimationFrame(loop)
```

## Testing strategy

- Logic: `tests/game.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
