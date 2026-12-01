# Personal Finance Toolkit: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Three calculators: savings, loan and payoff, with a schedule. |
| Logic | `finance.js` | Interest, payments, payoff and savings loops, schedule and validation. Your work. |
| Wiring | `app.js` | Reads each form, validates it and shows the results. Provided. |

## Data flow

```text
Submit → parseNumber for each field → compoundBalance | monthlyPayment + totalInterest + scheduleText | monthsToPayOff → formatMoney → display
```

## Testing strategy

- Logic: `tests/finance.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
