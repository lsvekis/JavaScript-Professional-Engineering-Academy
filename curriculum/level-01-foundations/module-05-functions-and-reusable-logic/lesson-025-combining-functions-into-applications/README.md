# Lesson 25: Combining functions into applications

Level 1 (JavaScript Foundations) · Module 5: Functions and Reusable Logic · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-025-combining-functions-into-applications/

## Objective

Break a problem into small single-purpose functions, compose them so one function's output feeds the next, test each function, and assemble a small application.

## Prerequisites

- Lesson 22: Parameters and arguments
- Lesson 23: Return values
- Lesson 24: Arrow functions

## Summary

- Decompose: one small function per step.
- Compose: pass return values from one function to the next.
- Validate with result objects; print only at the edges.
- Test each helper before connecting them.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-025-01 | A small pipeline | console | `examples/ex-025-01-pipeline.js` |
| ex-025-02 | Validation returns a result | console | `examples/ex-025-02-validate.js` |
| ex-025-03 | Testing each piece | console | `examples/ex-025-03-unit-tests.js` |
| ex-025-04 | Configuration as a parameter | console | `examples/ex-025-04-config.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-025-a** (type A): Fix the pipeline order · `exercises/exercise-025-a-fix-the-pipeline/`
- **exercise-025-b** (type B): Split the bill · `exercises/exercise-025-b-split-the-bill/`
- **exercise-025-c** (type C): Mini tip calculator · `exercises/exercise-025-c-mini-tip-app/`

## Debugging investigation

`debugging/debug-025-tip-added-twice/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
