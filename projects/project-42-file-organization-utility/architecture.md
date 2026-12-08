# File Organization Utility: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Entry point | `cli.js` | Passes node:fs/promises. Provided. |
| Logic | `organize.js` | categoryFor, planMoves, scan, applyMoves, summarize, runCli. Your work. |
| Test stand-in | `memory-fs.js` | In-memory node:fs/promises. Provided. |
| Browser terminal | `index.html + app.js` | Provided. |

## Data flow

```text
plan → scan(fs, dir) → planMoves(dir, names) → print · apply → applyMoves(fs, moves) → { moved, skipped } → write organize-log.json · undo → read log → rename back → unlink log
```

## Testing strategy

- Logic: `tests/organize.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
