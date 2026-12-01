# Expense Categorization Engine: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | Fictional transactions and the starting rules. Provided. |
| Logic | `engine.js` | Categorise, totals, ranking, uncategorised and rules. Your work. |
| Wiring | `app.js` | Keeps the rules, renders the tables and the rule form. Provided. |

## Data flow

```text
TRANSACTIONS + rules → categorizeAll → totalsByCategory → topCategories; monthlyTotals; uncategorized; rule form → addRule → re-render
```

## Testing strategy

- Logic: `tests/engine.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
