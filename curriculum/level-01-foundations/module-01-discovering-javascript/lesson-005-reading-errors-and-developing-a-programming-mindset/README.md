# Lesson 5: Reading errors and developing a programming mindset

Level 1 (JavaScript Foundations) · Module 1: Discovering JavaScript · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-005-reading-errors-and-developing-a-programming-mindset/

## Objective

Read an error message (type, message and line), tell syntax errors from runtime errors, and fix bugs with a repeatable reproduce–locate–inspect–change–verify loop.

## Prerequisites

- Lesson 4: Using the console and understanding output

## Summary

- Every error has a type, a message and a line: read all three.
- Syntax errors stop everything; runtime errors stop the program at the failing line.
- Silent logic bugs need investigation with labelled logs.
- Reproduce → locate → inspect → change one thing → verify.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-005-01 | A ReferenceError | console | `examples/ex-005-01-reference-error.js` |
| ex-005-02 | A TypeError | console | `examples/ex-005-02-type-error.js` |
| ex-005-03 | A SyntaxError stops everything | console | `examples/ex-005-03-syntax-error-stops-everything.js` |
| ex-005-04 | Investigate with logs | console | `examples/ex-005-04-investigate-with-logs.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-005-a** (type A): Fix the typo · `exercises/exercise-005-a-fix-the-typo/`
- **exercise-005-b** (type B): Make the program run · `exercises/exercise-005-b-make-it-run/`
- **exercise-005-c** (type C): An error-free score report · `exercises/exercise-005-c-score-report/`

## Debugging investigation

`debugging/debug-005-total-is-not-defined/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
