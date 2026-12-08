# AI-Powered Knowledge Management Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | List, note view, search, ask panel, new-note form. |
| Knowledge engine | `kb.js` | Links, graph, index, search, answerers, verification. Your work. |
| View | `app.js` | Renders notes and answers and forwards events. Your work. |

## Data flow

```text
Question → search(index, question, 3) → numbered sources → answerer (fixture or practice AI, with fallback) → verifyAnswer → answer + sources + check
```

## Testing strategy

- Logic: `tests/kb.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
