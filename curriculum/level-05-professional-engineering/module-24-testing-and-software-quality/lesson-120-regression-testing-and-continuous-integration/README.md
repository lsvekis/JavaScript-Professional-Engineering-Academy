# Lesson 120: Regression testing and continuous integration

Level 5 (Professional JavaScript Engineering) · Module 24: Testing and Software Quality · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-120-regression-testing-and-continuous-integration/

## Objective

Write regression tests for fixed bugs, measure coverage sensibly, find flaky tests, and run linting and tests automatically in a CI pipeline on every pull request.

## Prerequisites

- Lesson 119: Mocking and test fixtures
- Lesson 104: GitHub repositories and collaboration

## Summary

- Pin every fixed bug with a regression test.
- CI runs lint, tests and build on every change.
- Use coverage to find gaps, not as a goal.
- Fix flaky tests at the cause.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-120-01 | Pin a bug with a test | console | `examples/ex-120-01-regression-test.js` |
| ex-120-02 | What coverage does and does not tell you | console | `examples/ex-120-02-coverage.js` |
| ex-120-03 | Finding a flaky test | console | `examples/ex-120-03-flaky.js` |
| ex-120-04 | A CI workflow checker | console | `examples/ex-120-04-ci-workflow.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-120-a** (type A): Turn a bug report into a test · `exercises/exercise-120-a-write-regression/`
- **exercise-120-b** (type B): A CI pipeline runner · `exercises/exercise-120-b-pipeline-runner/`
- **exercise-120-c** (type C): A flaky test detector · `exercises/exercise-120-c-flaky-detector/`

## Debugging investigation

`debugging/debug-120-pipeline-continues/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
