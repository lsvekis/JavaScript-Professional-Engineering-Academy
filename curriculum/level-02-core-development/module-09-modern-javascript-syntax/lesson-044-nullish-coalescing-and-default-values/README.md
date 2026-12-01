# Lesson 44: Nullish coalescing and default values

Level 2 (Core JavaScript Development) · Module 9: Modern JavaScript Syntax · about 35 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-044-nullish-coalescing-and-default-values/

## Objective

Choose between ||, ?? and default parameters, and use ??= and ||= to fill in missing values without overwriting valid zeros and empty strings.

## Prerequisites

- Lesson 12: Logical operators
- Lesson 43: Optional chaining

## Summary

- || replaces any falsy value.
- ?? replaces only null and undefined.
- Default parameters apply for undefined arguments.
- ??= and ||= fill in values conditionally.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-044-01 | || versus ?? | console | `examples/ex-044-01-or-vs-nullish.js` |
| ex-044-02 | Default parameters | console | `examples/ex-044-02-default-params.js` |
| ex-044-03 | Fill in missing values | console | `examples/ex-044-03-logical-assignment.js` |
| ex-044-04 | Defaults can use earlier parameters | console | `examples/ex-044-04-defaults-refer.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-044-a** (type A): Keep a zero quantity · `exercises/exercise-044-a-keep-zero-quantity/`
- **exercise-044-b** (type B): Greeting with defaults · `exercises/exercise-044-b-greeting-default/`
- **exercise-044-c** (type C): Normalise options · `exercises/exercise-044-c-normalize-options/`

## Debugging investigation

`debugging/debug-044-free-shipping-charged/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
