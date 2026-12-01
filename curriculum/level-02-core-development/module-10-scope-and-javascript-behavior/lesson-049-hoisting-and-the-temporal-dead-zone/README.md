# Lesson 49: Hoisting and the temporal dead zone

Level 2 (Core JavaScript Development) · Module 10: Scope and JavaScript Behavior · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-049-hoisting-and-the-temporal-dead-zone/

## Objective

Explain hoisting for function declarations, var, let, const and function expressions, and recognise the temporal dead zone.

## Prerequisites

- Lesson 46: Global, function and block scope
- Lesson 16: For loops

## Summary

- Declarations are registered before code runs.
- Function declarations are fully hoisted.
- var is hoisted as undefined.
- let, const and class throw in their temporal dead zone.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-049-01 | Function declarations are hoisted | console | `examples/ex-049-01-function-hoisting.js` |
| ex-049-02 | var starts as undefined | console | `examples/ex-049-02-var-undefined.js` |
| ex-049-03 | The temporal dead zone | console | `examples/ex-049-03-tdz.js` |
| ex-049-04 | Function expressions are not hoisted as functions | console | `examples/ex-049-04-expression-early.js` |
| ex-049-05 | The TDZ is about time | console | `examples/ex-049-05-tdz-is-time.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-049-a** (type A): Fix the early call · `exercises/exercise-049-a-fix-early-arrow/`
- **exercise-049-b** (type B): Predict the hoisting · `exercises/exercise-049-b-predict-hoisting/`
- **exercise-049-c** (type C): Safe initialisation order · `exercises/exercise-049-c-safe-config-order/`

## Debugging investigation

`debugging/debug-049-startup-uses-tdz/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
