# Lesson 95: Refactoring and separation of concerns

Level 4 (Advanced JavaScript) · Module 19: Modules and Application Architecture · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-095-refactoring-and-separation-of-concerns/

## Objective

Refactor safely in small steps: protect behaviour with tests, extract functions, replace conditionals with data, remove duplication and separate logic from input and output.

## Prerequisites

- Lesson 92: Organizing multi-file applications
- Lesson 94: Design patterns and reusable services

## Summary

- Refactoring improves structure without changing behaviour.
- Protect behaviour with tests before you start.
- Work in small steps: extract, rename, flatten, de-duplicate.
- Separate pure logic from input and output.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-095-01 | Pin the behaviour first | console | `examples/ex-095-01-characterize.js` |
| ex-095-02 | Guard clauses instead of nesting | console | `examples/ex-095-02-guard-clauses.js` |
| ex-095-03 | Extract functions and separate effects | console | `examples/ex-095-03-extract.js` |
| ex-095-04 | Remove duplication with a parameter | console | `examples/ex-095-04-duplication.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-095-a** (type A): The refactor changed the result · `exercises/exercise-095-a-refactor-changed-behaviour/`
- **exercise-095-b** (type B): Flatten the nesting · `exercises/exercise-095-b-flatten-nesting/`
- **exercise-095-c** (type C): Refactor a sales report · `exercises/exercise-095-c-refactor-report/`

## Debugging investigation

`debugging/debug-095-extracted-function-mutates/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
