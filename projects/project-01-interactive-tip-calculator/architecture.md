# Interactive Tip Calculator: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Form with labelled inputs, error messages and results. |
| Logic | `tip.js` | Pure functions: calculateTip, totalWithTip, splitAmount, validateInputs. Your work. |
| Wiring | `app.js` | Reads the form on submit, calls validateInputs, shows errors or results. Provided. |

## Data flow

```text
Submit → validateInputs(text) → errors? show them : calculateTip / totalWithTip / splitAmount → format and display
```

## Testing strategy

- Logic: `tests/tip.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
