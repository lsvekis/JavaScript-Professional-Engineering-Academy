# Lesson 119: Mocking and test fixtures

Level 5 (Professional JavaScript Engineering) · Module 24: Testing and Software Quality · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-119-mocking-and-test-fixtures/

## Objective

Use test doubles: fakes, stubs and mocks; inject dependencies; control time and randomness; and build reusable fixtures and factories.

## Prerequisites

- Lesson 118: Test-driven development

## Summary

- Doubles replace real dependencies: stubs, mocks, fakes.
- Inject dependencies, time and randomness.
- Mock at the boundaries; keep your own code real.
- Use factories for short, valid test data.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-119-01 | Controlling time | console | `examples/ex-119-01-inject-clock.js` |
| ex-119-02 | Checking calls with a mock | console | `examples/ex-119-02-mock-calls.js` |
| ex-119-03 | A fake instead of a database | console | `examples/ex-119-03-fake-store.js` |
| ex-119-04 | Factories for test data | console | `examples/ex-119-04-factory.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-119-a** (type A): Make randomness testable · `exercises/exercise-119-a-inject-random/`
- **exercise-119-b** (type B): Test a retry with a mock · `exercises/exercise-119-b-mock-retry/`
- **exercise-119-c** (type C): Test a subscription service · `exercises/exercise-119-c-subscription-service/`

## Debugging investigation

`debugging/debug-119-real-dependency/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
