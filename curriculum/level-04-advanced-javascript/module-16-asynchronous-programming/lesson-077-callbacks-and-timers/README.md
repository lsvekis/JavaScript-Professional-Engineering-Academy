# Lesson 77: Callbacks and timers

Level 4 (Advanced JavaScript) · Module 16: Asynchronous Programming · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-077-callbacks-and-timers/

## Objective

Pass callbacks to timers and asynchronous functions, cancel timers with clearTimeout and clearInterval, handle errors with error-first callbacks, and recognise callback nesting problems.

## Prerequisites

- Lesson 76: Synchronous and asynchronous execution
- Lesson 23: Return values

## Summary

- A callback is a function handed over to be called later.
- Keep timer ids to cancel timers with clearTimeout and clearInterval.
- Error-first callbacks report (error, result).
- Debouncing restarts a timer so only the last event acts.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-077-01 | Pass the function, do not call it | console | `examples/ex-077-01-pass-function.js` |
| ex-077-02 | Cancelling a timer | console | `examples/ex-077-02-cancel.js` |
| ex-077-03 | Error-first callbacks | console | `examples/ex-077-03-error-first.js` |
| ex-077-04 | Debouncing a search box | console | `examples/ex-077-04-debounce.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-077-a** (type A): The poll never stops · `exercises/exercise-077-a-interval-never-stops/`
- **exercise-077-b** (type B): Repeat a callback n times · `exercises/exercise-077-b-repeat-times/`
- **exercise-077-c** (type C): Three dependent steps · `exercises/exercise-077-c-callback-steps/`

## Debugging investigation

`debugging/debug-077-wrong-timer-cleared/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
