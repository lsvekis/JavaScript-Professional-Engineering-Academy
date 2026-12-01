# Password Strength Explorer: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Password field, show/hide button, meter, label and advice. |
| Logic | `password.js` | Character checks, score, label, common list and advice. Your work. |
| Wiring | `app.js` | Updates the meter on every input event. Provided. |

## Data flow

```text
input event → assess(password) → { score, label, advice } → meter, label and advice
```

## Testing strategy

- Logic: `tests/password.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
