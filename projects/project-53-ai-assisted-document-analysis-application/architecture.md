# AI-Assisted Document Analysis Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Picker, text, analysis panels, provider controls. |
| Analysis and providers | `analysis.js` | Local analysis, providers, prompts, fallback, verification. Your work. |
| View | `app.js` | Renders results, chooses providers, shows progress. Your work. |

## Data flow

```text
Pick a document → local analysis (instant) · Analyze → analyzeDocument(doc, providers) → runTask(summarize) + runTask(classify) → first provider that answers → verifySummary → render with 'By …' and the check
```

## Testing strategy

- Logic: `tests/analysis.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
