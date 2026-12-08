# Lesson 78: Promises

Level 4 (Advanced JavaScript) · Module 16: Asynchronous Programming · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-078-promises/

## Objective

Create and consume promises, chain then, catch and finally, convert callback code to promises, and use Promise.all, allSettled, race and any.

## Prerequisites

- Lesson 77: Callbacks and timers

## Summary

- A promise stands for a future value: pending, then fulfilled or rejected.
- then, catch and finally return new promises and can be chained.
- Return from handlers to keep the chain connected; throw to reject.
- Promise.all, allSettled, race and any combine several promises.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-078-01 | Creating and using a promise | console | `examples/ex-078-01-create.js` |
| ex-078-02 | Chaining steps | console | `examples/ex-078-02-chain.js` |
| ex-078-03 | Turning a callback API into a promise | console | `examples/ex-078-03-promisify.js` |
| ex-078-04 | Running promises together | console | `examples/ex-078-04-combinators.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-078-a** (type A): The chain loses its value · `exercises/exercise-078-a-missing-return/`
- **exercise-078-b** (type B): A promise with a time limit · `exercises/exercise-078-b-timeout-promise/`
- **exercise-078-c** (type C): Load a dashboard in parallel · `exercises/exercise-078-c-load-dashboard/`

## Debugging investigation

`debugging/debug-078-swallowed-rejection/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
