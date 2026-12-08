# Project Management Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Order list, schedule table, timeline, progress, form. |
| Planning logic | `plan.js` | Graph order, schedule, critical path, status, validation. Your work. |
| View | `app.js` | Renders the plan and forwards events. Your work. |

## Data flow

```text
tasks → topoSort (cycle check) → schedule(start date) → analyzeSchedule → slack + critical path → table + timeline · tick → toggleDone (dependency check) → save → render
```

## Testing strategy

- Logic: `tests/plan.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
