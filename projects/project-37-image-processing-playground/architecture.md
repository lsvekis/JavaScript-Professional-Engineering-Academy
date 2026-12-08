# Image Processing Playground: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Two canvases, controls, pixel inspector, histogram. |
| Filters | `filters.js` | Pixel filters, pipeline, histogram. Your work. |
| View and events | `app.js` | Painting, controls, inspector, histogram bars. Your work. |

## Data flow

```text
Controls → currentSteps() → applyPipeline(source.data, steps) → paint(output) + renderHistogram · Click → inspectPixel(x, y)
```

## Testing strategy

- Logic: `tests/filters.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
