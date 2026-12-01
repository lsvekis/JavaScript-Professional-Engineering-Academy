# Number Guessing Game: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Guess form, feedback, range, attempts and score. |
| Logic | `game.js` | Guess checks, hints, range, status and score. Your work. |
| Wiring | `app.js` | Holds the game state and updates the page. Provided. |

## Data flow

```text
Submit → parseGuess → error? show it : checkGuess → hint → narrowLow/narrowHigh → gameStatus → score → display
```

## Testing strategy

- Logic: `tests/game.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
