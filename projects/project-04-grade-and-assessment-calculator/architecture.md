# Grade and Assessment Calculator: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Three assessment rows, a target and the results. |
| Logic | `grades.js` | Percentages, weights, letters, needed score and validation. Your work. |
| Wiring | `app.js` | Reads the rows, validates them and shows the results. Provided. |

## Data flow

```text
Submit → parseScore per row → percentage → weightedPoints → courseSoFar → letterGrade / gradePoints → neededOnRemaining → display
```

## Testing strategy

- Logic: `tests/grades.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
