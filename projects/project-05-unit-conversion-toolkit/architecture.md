# Unit Conversion Toolkit: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Value and unit form, quick text box and result. |
| Logic | `units.js` | Factors, conversions, categories, formatting and parsing. Your work. |
| Wiring | `app.js` | Reads the forms and shows results. Provided. |

## Data flow

```text
Submit → (parseQuantity) → convertUnits(value, from, to) → formatNumber → display
```

## Testing strategy

- Logic: `tests/units.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
