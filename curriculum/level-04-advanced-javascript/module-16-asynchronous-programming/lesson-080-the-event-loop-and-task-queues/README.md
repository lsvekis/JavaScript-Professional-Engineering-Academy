# Lesson 80: The event loop and task queues

Level 4 (Advanced JavaScript) · Module 16: Asynchronous Programming · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-080-the-event-loop-and-task-queues/

## Objective

Describe the event loop, the call stack, the task queue and the microtask queue, and use them to predict the order of synchronous code, promise callbacks and timers.

## Prerequisites

- Lesson 79: Async and await

## Summary

- The call stack runs one thing; queued callbacks wait for it to empty.
- Promise callbacks and code after await are microtasks.
- All microtasks run before the next task such as a timer.
- Yield with a task (setTimeout) to let the page render and respond.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-080-01 | Script, microtasks, tasks | console | `examples/ex-080-01-order.js` |
| ex-080-02 | Microtasks queued by microtasks | console | `examples/ex-080-02-nested.js` |
| ex-080-03 | Where await resumes | console | `examples/ex-080-03-await-order.js` |
| ex-080-04 | Yielding to keep the page responsive | console | `examples/ex-080-04-yield.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-080-a** (type A): Status checked before the promise · `exercises/exercise-080-a-status-too-soon/`
- **exercise-080-b** (type B): Make the order match · `exercises/exercise-080-b-predict-and-log/`
- **exercise-080-c** (type C): Record the event loop order · `exercises/exercise-080-c-trace-loop/`

## Debugging investigation

`debugging/debug-080-timer-before-data/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
