# Lesson 117: Integration testing

Level 5 (Professional JavaScript Engineering) · Module 24: Testing and Software Quality · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-117-integration-testing/

## Objective

Write integration tests that exercise several modules together, such as an API with its router, validation and database, with real requests and isolated test data.

## Prerequisites

- Lesson 116: Unit testing
- Lesson 114: Database integration fundamentals

## Summary

- Integration tests check pieces working together.
- Test from the outside: requests in, responses out.
- Start each test from known, isolated data.
- Await everything asynchronous.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-117-01 | Testing an API through requests | console | `examples/ex-117-01-api-test.js` |
| ex-117-02 | Unit tests pass, integration fails | console | `examples/ex-117-02-layers.js` |
| ex-117-03 | Testing a script with a real (in-memory) file system | console | `examples/ex-117-03-files-integration.js` |
| ex-117-04 | A user journey test | console | `examples/ex-117-04-journey.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-117-a** (type A): The test that passes too easily · `exercises/exercise-117-a-missing-await/`
- **exercise-117-b** (type B): Integration tests for an orders API · `exercises/exercise-117-b-test-orders-api/`
- **exercise-117-c** (type C): A reusable test harness · `exercises/exercise-117-c-test-harness/`

## Debugging investigation

`debugging/debug-117-test-order/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
