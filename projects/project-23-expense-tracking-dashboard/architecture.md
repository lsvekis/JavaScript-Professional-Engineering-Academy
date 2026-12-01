# Expense Tracking Dashboard: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Form, table and dashboard. |
| State | `tracker.js` | Validation, totals, bars, budget checks. Your work. |
| View and events | `app.js` | Rendering, form feedback, delete, storage. Your work. |

## Data flow

```text
Submit → validateExpense → errors? show + focus : expenses = [...expenses, e] → save → renderTable() + renderDashboard()
```

## Testing strategy

- Logic: `tests/tracker.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
