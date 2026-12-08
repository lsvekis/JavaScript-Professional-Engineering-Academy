# Interactive Data Visualization Studio: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Data editor, chart type, SVG, summary. |
| Chart maths | `chart.js` | Parsing, scales, layout, summary. Your work. |
| Drawing | `app.js` | SVG elements from the layout. Your work. |

## Data flow

```text
Input → parseData(text) → rows + errors → niceMax → barLayout / linePoints → SVG elements + summary
```

## Testing strategy

- Logic: `tests/chart.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
