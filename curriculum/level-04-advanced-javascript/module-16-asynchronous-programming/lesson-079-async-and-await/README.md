# Lesson 79: Async and await

Level 4 (Advanced JavaScript) · Module 16: Asynchronous Programming · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-079-async-and-await/

## Objective

Write async functions, await promises, handle errors with try/catch, and choose between sequential and parallel awaiting.

## Prerequisites

- Lesson 78: Promises

## Summary

- async functions return promises; await pauses only that function.
- A rejected await throws, so use try/catch.
- Await independent work together with Promise.all.
- Use for...of for sequential loops; forEach does not wait.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-079-01 | Await reads like normal code | console | `examples/ex-079-01-basic.js` |
| ex-079-02 | Errors with try/catch | console | `examples/ex-079-02-try-catch.js` |
| ex-079-03 | Sequential versus parallel | console | `examples/ex-079-03-parallel.js` |
| ex-079-04 | forEach does not wait | console | `examples/ex-079-04-foreach-trap.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-079-a** (type A): The price is [object Promise] · `exercises/exercise-079-a-forgot-await/`
- **exercise-079-b** (type B): Load with a fallback · `exercises/exercise-079-b-safe-load/`
- **exercise-079-c** (type C): An order summary from three requests · `exercises/exercise-079-c-order-summary/`

## Debugging investigation

`debugging/debug-079-foreach-async-total/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
