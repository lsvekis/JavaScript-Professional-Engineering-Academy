# Secure Form Processing Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Sign-up form, strength meter, comment box, log. |
| Rules | `secure.js` | Validation, strength, cleaning, escaping, rate limit, tokens, redaction. Your work. |
| View and events | `app.js` | Field errors, meter, preview, submission flow, log. Your work. |

## Data flow

```text
Submit → limiter.attempt() → verifyToken(csrf) → validateSignup → field errors or welcome → log(redact(data)) · Comment input → cleanComment → textContent + escapeHtml view
```

## Testing strategy

- Logic: `tests/secure.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
