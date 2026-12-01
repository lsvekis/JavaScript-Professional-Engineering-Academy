# Lesson 28: Searching and sorting arrays

Level 2 (Core JavaScript Development) · Module 6: Arrays and Collections · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-028-searching-and-sorting-arrays/

## Objective

Search arrays with includes, indexOf, find and findIndex, sort strings and numbers correctly with compare functions, and avoid sorting shared data in place.

## Prerequisites

- Lesson 27: Adding and removing elements
- Lesson 24: Arrow functions

## Summary

- includes and indexOf search by value; find and findIndex search by rule.
- indexOf and findIndex return -1 when nothing is found.
- sort() compares text; pass (a, b) => a - b for numbers.
- sort mutates: copy first when the order matters elsewhere.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-028-01 | Searching by value | console | `examples/ex-028-01-search-by-value.js` |
| ex-028-02 | Searching by a rule | console | `examples/ex-028-02-find-by-rule.js` |
| ex-028-03 | Sorting numbers correctly | console | `examples/ex-028-03-number-sort.js` |
| ex-028-04 | Sorting objects by a property | console | `examples/ex-028-04-sort-objects.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-028-a** (type A): Fix the number sort · `exercises/exercise-028-a-fix-the-number-sort/`
- **exercise-028-b** (type B): Find the order · `exercises/exercise-028-b-find-the-order/`
- **exercise-028-c** (type C): Top three without changing the data · `exercises/exercise-028-c-top-three/`

## Debugging investigation

`debugging/debug-028-cheapest-is-most-expensive/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
