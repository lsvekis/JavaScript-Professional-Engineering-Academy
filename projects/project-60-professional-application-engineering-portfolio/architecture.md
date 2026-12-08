# Professional Application Engineering Portfolio: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Cards, matrix, summary, previews, form, import/export. |
| Portfolio rules | `portfolio.js` | Validation, readiness, matrix, sorting, writing, import/export. Your work. |
| View | `app.js` | Renders and forwards events. Your work. |

## Data flow

```text
entries → readiness + skillsMatrix + portfolioSummary → cards, matrix, summary · Add → validateEntry → save · Write → toMarkdown / caseStudy · Export ↔ importPortfolio
```

## Testing strategy

- Logic: `tests/portfolio.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
