# Web Performance Diagnostics Toolkit: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Resource table, issues, budget form, benchmark. |
| Analysis | `perf.js` | stats, formatMs, analyzeResources, checkBudget, benchmark, compare. Your work. |
| View and events | `app.js` | Tables, lists, buttons. Your work. |

## Data flow

```text
RESOURCES → stats(durations) + analyzeResources → tables and issues · Budget form → checkBudget → pass/fail rows · Run → benchmark(a), benchmark(b) → compare
```

## Testing strategy

- Logic: `tests/perf.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
