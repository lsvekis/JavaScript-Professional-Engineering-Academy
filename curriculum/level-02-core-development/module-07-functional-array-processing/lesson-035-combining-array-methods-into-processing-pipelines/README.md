# Lesson 35: Combining array methods into processing pipelines

Level 2 (Core JavaScript Development) · Module 7: Functional Array Processing · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-035-combining-array-methods-into-processing-pipelines/

## Objective

Chain filter, map, sort, slice and reduce into a processing pipeline, order the steps for correctness and efficiency, and debug a pipeline one step at a time.

## Prerequisites

- Lesson 32: map and transformations
- Lesson 33: filter and selection
- Lesson 34: reduce and aggregation

## Summary

- Chain array methods: each returns the input of the next.
- Filter early, sort before slice, map for display, reduce to finish.
- Copy before sorting shared data.
- Name steps and inspect intermediate results to debug.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-035-01 | Filter, then map | console | `examples/ex-035-01-filter-map.js` |
| ex-035-02 | Top three | console | `examples/ex-035-02-top-n.js` |
| ex-035-03 | Ending with reduce | console | `examples/ex-035-03-end-with-reduce.js` |
| ex-035-04 | Named steps | console | `examples/ex-035-04-named-steps.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-035-a** (type A): Sort before slicing · `exercises/exercise-035-a-sort-before-slice/`
- **exercise-035-b** (type B): Word statistics · `exercises/exercise-035-b-word-stats/`
- **exercise-035-c** (type C): Regional sales report · `exercises/exercise-035-c-sales-report/`

## Debugging investigation

`debugging/debug-035-discount-applied-to-everything/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
