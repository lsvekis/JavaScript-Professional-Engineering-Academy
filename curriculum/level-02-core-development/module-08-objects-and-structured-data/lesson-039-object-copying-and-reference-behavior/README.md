# Lesson 39: Object copying and reference behavior

Level 2 (Core JavaScript Development) · Module 8: Objects and Structured Data · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-039-object-copying-and-reference-behavior/

## Objective

Explain value versus reference, predict when two variables share one object, make shallow copies with spread and deep copies with structuredClone, and compare objects correctly.

## Prerequisites

- Lesson 38: Nested objects and arrays

## Summary

- Primitives are copied; objects are shared by reference.
- Spread makes a shallow copy.
- structuredClone makes a deep copy.
- === compares references, not contents.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-039-01 | Primitives are copied | console | `examples/ex-039-01-primitives-copy.js` |
| ex-039-02 | Objects are shared | console | `examples/ex-039-02-shared-reference.js` |
| ex-039-03 | Shallow copies share nested objects | console | `examples/ex-039-03-shallow-copy.js` |
| ex-039-04 | Deep copies and equality | console | `examples/ex-039-04-deep-copy-equality.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-039-a** (type A): Copy before changing · `exercises/exercise-039-a-copy-before-change/`
- **exercise-039-b** (type B): Immutable nested update · `exercises/exercise-039-b-immutable-update/`
- **exercise-039-c** (type C): Draft order editor · `exercises/exercise-039-c-draft-order/`

## Debugging investigation

`debugging/debug-039-template-changes-every-invoice/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
