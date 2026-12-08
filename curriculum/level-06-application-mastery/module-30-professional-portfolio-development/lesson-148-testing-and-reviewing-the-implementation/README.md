# Lesson 148: Testing and reviewing the implementation

Level 6 (Application Development Mastery) · Module 30: Professional Portfolio Development · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-148-testing-and-reviewing-the-implementation/

## Objective

Test and review a finished implementation: balance unit, integration and end-to-end tests, measure coverage meaningfully, review your own code with a checklist, run accessibility and performance checks, and track and fix the findings.

## Prerequisites

- Lesson 147: Building a complete application
- Lesson 116: Unit testing
- Lesson 120: Regression testing and continuous integration

## Summary

- Balance unit, integration and end-to-end tests.
- Use coverage to find gaps, not to prove correctness.
- Self-review with a checklist; run audits.
- Record findings by severity and fix the important ones.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-148-01 | Checking the test pyramid | console | `examples/ex-148-01-pyramid.js` |
| ex-148-02 | Coverage is not correctness | console | `examples/ex-148-02-coverage-trap.js` |
| ex-148-03 | A self-review checklist | console | `examples/ex-148-03-checklist.js` |
| ex-148-04 | An end-to-end journey with the practice server | console | `examples/ex-148-04-e2e.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-148-a** (type A): The test that cannot fail · `exercises/exercise-148-a-assert-nothing/`
- **exercise-148-b** (type B): Track review findings · `exercises/exercise-148-b-findings/`
- **exercise-148-c** (type C): A mini test runner with coverage of requirements · `exercises/exercise-148-c-mini-runner/`

## Debugging investigation

`debugging/debug-148-async-test-passes/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
