# Lesson 46: Global, function and block scope

Level 2 (Core JavaScript Development) · Module 10: Scope and JavaScript Behavior · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-046-global-function-and-block-scope/

## Objective

Explain global, function and block scope, predict which variable a name refers to, and keep variables in the smallest scope that needs them.

## Prerequisites

- Lesson 16: For loops
- Lesson 21: Function declarations and expressions

## Summary

- Scope decides where a variable is visible.
- let and const are block-scoped; var is function-scoped.
- Inner names shadow outer names.
- Declare variables in the smallest scope that needs them.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-046-01 | Function scope | console | `examples/ex-046-01-function-scope.js` |
| ex-046-02 | Block scope | console | `examples/ex-046-02-block-scope.js` |
| ex-046-03 | Shadowing | console | `examples/ex-046-03-shadowing.js` |
| ex-046-04 | var ignores blocks | console | `examples/ex-046-04-var-vs-let.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-046-a** (type A): Fix the out-of-scope variable · `exercises/exercise-046-a-fix-out-of-scope/`
- **exercise-046-b** (type B): Untangle shadowing · `exercises/exercise-046-b-predict-shadowing/`
- **exercise-046-c** (type C): Scoped report · `exercises/exercise-046-c-scoped-report/`

## Debugging investigation

`debugging/debug-046-count-reset-each-click/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
