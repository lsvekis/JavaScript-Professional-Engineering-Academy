# Habit Tracking Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Grid table, summary, add form. |
| State | `habits.js` | Dates, toggling, streaks, rates, adding. Your work. |
| View and events | `app.js` | renderGrid, summary, events, storage. Your work. |

## Data flow

```text
Click a day → habits = toggleDay(habits, id, day) → save → renderGrid() + renderSummary()
```

## Testing strategy

- Logic: `tests/habits.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
