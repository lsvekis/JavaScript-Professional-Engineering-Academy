# Lesson 10: Type conversion and type checking

Level 1 (JavaScript Foundations) · Module 2: Variables, Values and Types · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-010-type-conversion-and-type-checking/

## Objective

Check types with typeof, convert explicitly with Number, String and Boolean, parse with parseInt and parseFloat, and predict implicit conversions.

## Prerequisites

- Lesson 7: Strings and template literals
- Lesson 8: Numbers and mathematical operations
- Lesson 9: Booleans, null and undefined

## Summary

- typeof names a value's type; arrays and null report "object".
- Convert on purpose with Number, String and Boolean.
- parseInt and parseFloat read numbers from the start of text.
- + joins text; other arithmetic converts to numbers. Check for NaN and empty input.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-010-01 | typeof every kind of value | console | `examples/ex-010-01-typeof-everything.js` |
| ex-010-02 | Explicit conversion | console | `examples/ex-010-02-explicit-conversion.js` |
| ex-010-03 | parseInt and parseFloat | console | `examples/ex-010-03-parse-functions.js` |
| ex-010-04 | Implicit coercion | console | `examples/ex-010-04-implicit-coercion.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-010-a** (type A): Fix the form total · `exercises/exercise-010-a-fix-the-form-total/`
- **exercise-010-b** (type B): Read the measurements · `exercises/exercise-010-b-read-the-measurements/`
- **exercise-010-c** (type C): Validate an age field · `exercises/exercise-010-c-validate-age-field/`

## Debugging investigation

`debugging/debug-010-ticket-count-2010/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
