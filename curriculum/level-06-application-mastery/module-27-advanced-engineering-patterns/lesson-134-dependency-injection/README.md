# Lesson 134: Dependency injection

Level 6 (Application Development Mastery) · Module 27: Advanced Engineering Patterns · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-134-dependency-injection/

## Objective

Apply dependency injection: pass collaborators in through parameters or constructors, compose the application in one place, swap real implementations for fakes in tests, and avoid hidden globals.

## Prerequisites

- Lesson 133: Repository and service layers
- Lesson 119: Mocking and test fixtures

## Summary

- Pass dependencies in; do not create them inside.
- Inject time, randomness and ids too.
- Wire real objects in one composition root.
- Swap in fakes and mocks for tests.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-134-01 | Hidden dependencies make tests flaky | console | `examples/ex-134-01-hidden.js` |
| ex-134-02 | Injecting through a factory | console | `examples/ex-134-02-constructor.js` |
| ex-134-03 | A composition root | console | `examples/ex-134-03-root.js` |
| ex-134-04 | Fakes and mocks from the academy runtime | console | `examples/ex-134-04-fake-vs-mock.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-134-a** (type A): The untestable coupon · `exercises/exercise-134-a-random-coupon/`
- **exercise-134-b** (type B): Inject the storage · `exercises/exercise-134-b-inject-repo/`
- **exercise-134-c** (type C): A renewal job with injected dependencies · `exercises/exercise-134-c-subscription-renewal/`

## Debugging investigation

`debugging/debug-134-default-ignored/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
