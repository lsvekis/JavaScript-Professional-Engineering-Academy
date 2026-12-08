# Personal Learning Management System: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Cards, course page, quiz, notices, certificate. |
| Domain and service | `lms.js` | createBus, completeLesson, courseProgress, gradeQuiz, isComplete, createLms, nextLesson, certificate, overview. Your work. |
| View | `app.js` | Renders state and subscribes to events. Your work. |

## Data flow

```text
Click → lms.complete(course, lesson) → state changes → bus.emit('lesson:completed') → notices + cards + storage · last step → bus.emit('course:completed') → certificate
```

## Testing strategy

- Logic: `tests/lms.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
