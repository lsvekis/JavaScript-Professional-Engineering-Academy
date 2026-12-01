# Lesson 47: Lexical environments

Level 2 (Core JavaScript Development) · Module 10: Scope and JavaScript Behavior · about 35 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-047-lexical-environments/

## Objective

Describe lexical scope and the scope chain, and predict variable lookup by reading where functions are defined, not where they are called.

## Prerequisites

- Lesson 46: Global, function and block scope

## Summary

- Scope is lexical: decided by where code is written.
- Lookup walks outward along the scope chain.
- Each call creates a new environment linked to its definition's scope.
- Pass values in as parameters rather than relying on the caller.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-047-01 | Walking the chain | console | `examples/ex-047-01-chain.js` |
| ex-047-02 | Where it was written | console | `examples/ex-047-02-defined-not-called.js` |
| ex-047-03 | Outer cannot see inner | console | `examples/ex-047-03-outer-cannot-see.js` |
| ex-047-04 | A new environment per call | console | `examples/ex-047-04-each-call.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-047-a** (type A): Pass the value in · `exercises/exercise-047-a-pass-the-value/`
- **exercise-047-b** (type B): Trace the lookup · `exercises/exercise-047-b-trace-lookup/`
- **exercise-047-c** (type C): Configuration reader · `exercises/exercise-047-c-config-reader/`

## Debugging investigation

`debugging/debug-047-helper-reads-wrong-rate/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
