# Lesson 40: Modeling real-world information

Level 2 (Core JavaScript Development) · Module 8: Objects and Structured Data · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-040-modeling-real-world-information/

## Objective

Model real-world entities as objects and collections, choose property names and types, link records by id, write factory and validation functions, and derive values instead of storing duplicates.

## Prerequisites

- Lesson 36: Creating JavaScript objects
- Lesson 37: Properties, methods and dynamic keys
- Lesson 38: Nested objects and arrays
- Lesson 39: Object copying and reference behavior

## Summary

- List entities and their properties first.
- Link records by id; do not copy shared data.
- Use factories for consistent shapes and validation.
- Derive totals and statuses from stored facts.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-040-01 | Entities and links | console | `examples/ex-040-01-entities.js` |
| ex-040-02 | A factory with defaults and validation | console | `examples/ex-040-02-factory.js` |
| ex-040-03 | Derive, do not duplicate | console | `examples/ex-040-03-derived.js` |
| ex-040-04 | One status instead of many booleans | console | `examples/ex-040-04-status-field.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-040-a** (type A): Link by id · `exercises/exercise-040-a-link-by-id/`
- **exercise-040-b** (type B): Derive the totals · `exercises/exercise-040-b-derive-totals/`
- **exercise-040-c** (type C): Event booking model · `exercises/exercise-040-c-event-model/`

## Debugging investigation

`debugging/debug-040-renamed-product-old-in-orders/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
