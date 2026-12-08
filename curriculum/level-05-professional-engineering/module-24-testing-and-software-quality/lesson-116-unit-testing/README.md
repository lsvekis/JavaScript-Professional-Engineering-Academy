# Lesson 116: Unit testing

Level 5 (Professional JavaScript Engineering) · Module 24: Testing and Software Quality · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-116-unit-testing/

## Objective

Write unit tests: arrange, act and assert; choose meaningful cases including edge cases; use equal, deepEqual and throws; and read failing test output.

## Prerequisites

- Lesson 115: Authentication and authorization concepts

## Summary

- Unit tests check small pieces automatically.
- Arrange, act, assert.
- Use deepEqual for structures and throws for errors.
- Cover edge cases and keep tests fast and isolated.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-116-01 | Arrange, act, assert | console | `examples/ex-116-01-aaa.js` |
| ex-116-02 | Reading a failing test | console | `examples/ex-116-02-failing-test.js` |
| ex-116-03 | Objects, arrays and errors | console | `examples/ex-116-03-deep-and-throws.js` |
| ex-116-04 | Table-driven tests | console | `examples/ex-116-04-table-tests.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-116-a** (type A): The test that always fails · `exercises/exercise-116-a-wrong-assertion/`
- **exercise-116-b** (type B): Write the tests · `exercises/exercise-116-b-test-slugify/`
- **exercise-116-c** (type C): Test-first password rules · `exercises/exercise-116-c-password-rules/`

## Debugging investigation

`debugging/debug-116-shared-state-tests/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
