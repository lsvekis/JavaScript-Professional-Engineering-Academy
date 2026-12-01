# Lesson 9: Booleans, null and undefined

Level 1 (JavaScript Foundations) · Module 2: Variables, Values and Types · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-009-booleans-null-and-undefined/

## Objective

Use booleans, understand truthy and falsy values, and tell undefined (not assigned) from null (deliberately empty).

## Prerequisites

- Lesson 6: Variables with let and const

## Summary

- Booleans are true or false; comparisons produce them.
- undefined means not assigned; null means empty on purpose.
- Six values are falsy: false, 0, "", null, undefined, NaN.
- Use ?? for defaults when 0 or "" are valid values.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-009-01 | Booleans from comparisons | console | `examples/ex-009-01-booleans-from-comparisons.js` |
| ex-009-02 | undefined versus null | console | `examples/ex-009-02-undefined-vs-null.js` |
| ex-009-03 | Truthy and falsy | console | `examples/ex-009-03-truthy-falsy.js` |
| ex-009-04 | When 0 is a real value | console | `examples/ex-009-04-zero-is-data.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-009-a** (type A): Predict truthiness · `exercises/exercise-009-a-is-it-truthy/`
- **exercise-009-b** (type B): Checkout flags · `exercises/exercise-009-b-checkout-flags/`
- **exercise-009-c** (type C): Profile defaults · `exercises/exercise-009-c-profile-defaults/`

## Debugging investigation

`debugging/debug-009-free-items-become-one/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
