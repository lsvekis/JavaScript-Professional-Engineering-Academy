# Interactive Quiz Game: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Data | `questions.js` | The questions, options and answers. Provided. |
| Logic | `quiz.js` | Answer checks, points, streaks, progress and results. Your work. |
| Wiring | `app.js` | Shows a question, handles option clicks and the end screen. Provided. |

## Data flow

```text
Click option → isCorrect → pointsFor(streak) → streakAfter → nextIndex → render question or results (percentScore, resultMessage)
```

## Testing strategy

- Logic: `tests/quiz.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
