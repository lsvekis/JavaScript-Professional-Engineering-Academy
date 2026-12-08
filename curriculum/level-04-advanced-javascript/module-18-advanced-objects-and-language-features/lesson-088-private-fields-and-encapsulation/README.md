# Lesson 88: Private fields and encapsulation

Level 4 (Advanced JavaScript) · Module 18: Advanced Objects and Language Features · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-088-private-fields-and-encapsulation/

## Objective

Encapsulate state with private fields and methods (#), expose a small public API, and validate every change.

## Prerequisites

- Lesson 87: Classes and constructors

## Summary

- Encapsulation hides state behind a small public API.
- #fields and #methods are only reachable inside the class.
- Validate changes in one place to keep invariants true.
- Return copies, not internal arrays or objects.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-088-01 | A private field | console | `examples/ex-088-01-private-field.js` |
| ex-088-02 | Private helper methods | console | `examples/ex-088-02-private-method.js` |
| ex-088-03 | Return copies, not internals | console | `examples/ex-088-03-defensive-copy.js` |
| ex-088-04 | Brand checks with #field in | console | `examples/ex-088-04-brand-check.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-088-a** (type A): The score can be cheated · `exercises/exercise-088-a-underscore-not-private/`
- **exercise-088-b** (type B): A thermostat with limits · `exercises/exercise-088-b-temperature-range/`
- **exercise-088-c** (type C): An encapsulated to-do store · `exercises/exercise-088-c-todo-store/`

## Debugging investigation

`debugging/debug-088-leaked-internal-array/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
