# Survey Results Analyzer: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | Fictional responses and stop words. Provided. |
| Logic | `survey.js` | Averages, counts, NPS, word frequency and team comparison. Your work. |
| Wiring | `app.js` | Renders the report and the team selector. Provided. |

## Data flow

```text
RESPONSES → averageOf / ratingCounts / featureRanking / nps / topWords / byTeam → render
```

## Testing strategy

- Logic: `tests/survey.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
