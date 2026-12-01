# Lesson 31: forEach and iteration

Level 2 (Core JavaScript Development) · Module 7: Functional Array Processing · about 35 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-031-foreach-and-iteration/

## Objective

Use forEach with its element, index and array parameters, write callbacks inline or by name, and know when forEach is the wrong tool.

## Prerequisites

- Lesson 24: Arrow functions
- Lesson 29: Iterating over collections

## Summary

- forEach calls a function for every element.
- The callback receives element, index and array.
- forEach returns undefined: use it for side effects.
- It cannot be stopped early.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-031-01 | Doing something for each element | console | `examples/ex-031-01-print-each.js` |
| ex-031-02 | Passing a named function | console | `examples/ex-031-02-named-callback.js` |
| ex-031-03 | Updating an outer variable | console | `examples/ex-031-03-outer-total.js` |
| ex-031-04 | Element, index and array | console | `examples/ex-031-04-all-three-args.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-031-a** (type A): Pass the function, do not call it · `exercises/exercise-031-a-pass-not-call/`
- **exercise-031-b** (type B): Receipt lines · `exercises/exercise-031-b-receipt-lines/`
- **exercise-031-c** (type C): Tally the votes · `exercises/exercise-031-c-tally-votes/`

## Debugging investigation

`debugging/debug-031-total-resets-each-time/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
