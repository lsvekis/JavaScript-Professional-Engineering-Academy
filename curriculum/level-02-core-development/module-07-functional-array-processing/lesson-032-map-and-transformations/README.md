# Lesson 32: map and transformations

Level 2 (Core JavaScript Development) · Module 7: Functional Array Processing · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-032-map-and-transformations/

## Objective

Use map to transform every element into a new array, return values correctly from callbacks, map arrays of objects to new shapes, and keep the original unchanged.

## Prerequisites

- Lesson 31: forEach and iteration

## Summary

- map returns a new array of the same length.
- The callback must return the new value.
- map does not change the original, unless the callback mutates objects.
- Use spread to create new objects inside map.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-032-01 | Transform numbers | console | `examples/ex-032-01-transform-numbers.js` |
| ex-032-02 | Objects to display strings | console | `examples/ex-032-02-objects-to-strings.js` |
| ex-032-03 | A block body needs return | console | `examples/ex-032-03-missing-return.js` |
| ex-032-04 | New objects, original untouched | console | `examples/ex-032-04-new-objects.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-032-a** (type A): Return from the callback · `exercises/exercise-032-a-return-from-map/`
- **exercise-032-b** (type B): Convert currency · `exercises/exercise-032-b-convert-currency/`
- **exercise-032-c** (type C): Student report cards · `exercises/exercise-032-c-student-cards/`

## Debugging investigation

`debugging/debug-032-sale-prices-change-catalogue/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
