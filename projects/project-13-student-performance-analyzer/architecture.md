# Student Performance Analyzer: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `data.js` | Fictional students with nested scores. Provided. |
| Logic | `analyzer.js` | Averages, letters, ranking, subject averages, distribution and support list. Your work. |
| Wiring | `app.js` | Renders the tables and the threshold control. Provided. |

## Data flow

```text
STUDENTS → studentSummaries → rankStudents / gradeDistribution; STUDENTS → subjectAverages; needsSupport(threshold) → render
```

## Testing strategy

- Logic: `tests/analyzer.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
