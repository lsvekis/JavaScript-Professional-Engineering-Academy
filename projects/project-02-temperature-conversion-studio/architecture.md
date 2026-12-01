# Temperature Conversion Studio: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Conversion form, result, description and table form. |
| Logic | `convert.js` | Pure functions for conversions, descriptions, validation and the table. Your work. |
| Wiring | `app.js` | Reads the forms, calls convert.js and shows the results. Provided. |

## Data flow

```text
Submit → parseTemperature(text, unit) → error? show it : convert(value, from, to) → roundTo → describeTemperature → display
```

## Testing strategy

- Logic: `tests/convert.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
