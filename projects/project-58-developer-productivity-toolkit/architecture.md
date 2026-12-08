# Developer Productivity Toolkit: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Picker, generated options, input/output, history, pipeline, share. |
| Registry and tools | `toolkit.js` | createRegistry, the tool functions, pipelines, share codes. Your work. |
| View | `app.js` | Builds controls from tool descriptions and shows results. Your work. |

## Data flow

```text
Pick a tool → renderOptions(tool.options) → input/option change → registry.run(id, input, options) → { ok, output, info } or { ok: false, error } → output + history
```

## Testing strategy

- Logic: `tests/toolkit.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
