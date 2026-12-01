# Lesson 29: Iterating over collections

Level 2 (Core JavaScript Development) · Module 6: Arrays and Collections · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-029-iterating-over-collections/

## Objective

Iterate arrays with for, for...of, entries() and forEach, choose the right loop for the task, and iterate strings and arrays of objects.

## Prerequisites

- Lesson 16: For loops
- Lesson 28: Searching and sorting arrays

## Summary

- for...of is the clearest loop for values.
- entries() gives index and value.
- forEach calls a function per element but cannot break.
- Avoid for...in for arrays.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-029-01 | Three loops, one result | console | `examples/ex-029-01-three-loops.js` |
| ex-029-02 | Index and value together | console | `examples/ex-029-02-entries.js` |
| ex-029-03 | Looping over objects | console | `examples/ex-029-03-objects-loop.js` |
| ex-029-04 | Strings are iterable | console | `examples/ex-029-04-string-iteration.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-029-a** (type A): Values, not keys · `exercises/exercise-029-a-for-in-to-for-of/`
- **exercise-029-b** (type B): Numbered list · `exercises/exercise-029-b-numbered-list/`
- **exercise-029-c** (type C): Low-stock report · `exercises/exercise-029-c-stock-report/`

## Debugging investigation

`debugging/debug-029-removing-skips-items/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
