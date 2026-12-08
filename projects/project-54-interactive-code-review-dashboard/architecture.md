# Interactive Code Review Dashboard: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Files, code view, findings, risk, decision. |
| Review engine | `review.js` | Diff parser, rules, scoring, decisions. Your work. |
| View | `app.js` | Renders and handles filter, file and dismiss events. Your work. |

## Data flow

```text
DIFF → parseDiff → files · reviewDiff(files, RULES) → findings → riskScore · dismiss(id, reason) → openFindings → decide → reviewMarkdown
```

## Testing strategy

- Logic: `tests/review.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
