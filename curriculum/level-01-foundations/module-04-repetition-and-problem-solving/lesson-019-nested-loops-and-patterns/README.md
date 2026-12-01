# Lesson 19: Nested loops and patterns

Level 1 (JavaScript Foundations) · Module 4: Repetition and Problem-Solving · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-019-nested-loops-and-patterns/

## Objective

Write nested loops, predict how many times the inner body runs, build text patterns and grids, and recognise when nesting becomes slow.

## Prerequisites

- Lesson 16: For loops
- Lesson 18: Break and continue

## Summary

- The inner loop runs fully for each outer iteration.
- Total inner runs = outer × inner.
- Build a row in the outer loop, print it after the inner loop.
- Nested loops over the same data grow quadratically.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-019-01 | Labelling seats | console | `examples/ex-019-01-seat-labels.js` |
| ex-019-02 | A star triangle | console | `examples/ex-019-02-triangle.js` |
| ex-019-03 | Counting inner iterations | console | `examples/ex-019-03-count-iterations.js` |
| ex-019-04 | Reading a grid | console | `examples/ex-019-04-grid-sum.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-019-a** (type A): Rows, not a column · `exercises/exercise-019-a-grid-not-column/`
- **exercise-019-b** (type B): Multiplication grid · `exercises/exercise-019-b-multiplication-grid/`
- **exercise-019-c** (type C): Find matching pairs · `exercises/exercise-019-c-matching-pairs/`

## Debugging investigation

`debugging/debug-019-row-totals-keep-growing/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
