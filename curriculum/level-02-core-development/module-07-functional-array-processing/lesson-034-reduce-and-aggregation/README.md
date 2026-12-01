# Lesson 34: reduce and aggregation

Level 2 (Core JavaScript Development) · Module 7: Functional Array Processing · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-034-reduce-and-aggregation/

## Objective

Use reduce to combine a list into one value, always provide an initial value, build totals, maximums, counts and grouped objects, and read a reduce call step by step.

## Prerequisites

- Lesson 32: map and transformations
- Lesson 33: filter and selection

## Summary

- reduce combines a list into one value with an accumulator.
- Always pass an initial value.
- The reducer must return the accumulator every time.
- Use reduce for totals, maximums, counts and groups.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-034-01 | Summing with reduce | console | `examples/ex-034-01-sum.js` |
| ex-034-02 | Finding the maximum | console | `examples/ex-034-02-max.js` |
| ex-034-03 | Counting per category | console | `examples/ex-034-03-count-by.js` |
| ex-034-04 | Totals per group | console | `examples/ex-034-04-group-total.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-034-a** (type A): Return the accumulator · `exercises/exercise-034-a-return-the-accumulator/`
- **exercise-034-b** (type B): Cart total from objects · `exercises/exercise-034-b-cart-total/`
- **exercise-034-c** (type C): Group tasks by owner · `exercises/exercise-034-c-group-tasks/`

## Debugging investigation

`debugging/debug-034-average-rating-wrong/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
