# Personal Budget Calculator: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Income, expense and goal fields with the summary. |
| Logic | `budget.js` | Income, totals, status, 50/30/20, months to goal and validation. Your work. |
| Wiring | `app.js` | Reads the form, validates every field and shows the summary. Provided. |

## Data flow

```text
Submit → parseAmount for each field → errors? show them : monthlyIncome → totalExpenses → remaining → budgetStatus / ruleAmount / monthsToGoal → display
```

## Testing strategy

- Logic: `tests/budget.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
