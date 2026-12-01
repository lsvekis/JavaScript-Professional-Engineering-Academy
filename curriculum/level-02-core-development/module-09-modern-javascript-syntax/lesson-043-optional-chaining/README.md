# Lesson 43: Optional chaining

Level 2 (Core JavaScript Development) · Module 9: Modern JavaScript Syntax · about 35 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-043-optional-chaining/

## Objective

Read nested properties, call methods and index arrays safely with optional chaining, and combine it with fallbacks.

## Prerequisites

- Lesson 38: Nested objects and arrays

## Summary

- ?. returns undefined instead of throwing when the left side is nullish.
- Works for properties, brackets and calls.
- Pair it with ?? for a fallback.
- Use it only where data is genuinely optional.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-043-01 | Read nested data safely | console | `examples/ex-043-01-safe-read.js` |
| ex-043-02 | Add a fallback | console | `examples/ex-043-02-with-fallback.js` |
| ex-043-03 | Optional method call | console | `examples/ex-043-03-optional-call.js` |
| ex-043-04 | Optional indexing | console | `examples/ex-043-04-optional-index.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-043-a** (type A): Stop the crash · `exercises/exercise-043-a-stop-the-crash/`
- **exercise-043-b** (type B): First tag or none · `exercises/exercise-043-b-first-tag/`
- **exercise-043-c** (type C): Shipping label · `exercises/exercise-043-c-shipping-label/`

## Debugging investigation

`debugging/debug-043-chain-still-crashes/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
