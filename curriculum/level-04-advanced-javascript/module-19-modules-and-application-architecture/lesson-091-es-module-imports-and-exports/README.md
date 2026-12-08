# Lesson 91: ES module imports and exports

Level 4 (Advanced JavaScript) · Module 19: Modules and Application Architecture · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-091-es-module-imports-and-exports/

## Objective

Use ES module syntax: named and default exports, import forms, namespaces, live bindings, module scope and dynamic import().

## Prerequisites

- Lesson 79: Async and await
- Lesson 75: Building maintainable browser applications

## Summary

- Modules have their own scope and share through export and import.
- Named exports use braces; the default export does not.
- Imports are live, read-only bindings; a module runs once.
- import() loads code on demand.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-091-01 | Named and default exports | console | `examples/ex-091-01-named-default.js` |
| ex-091-02 | Live bindings and read-only imports | console | `examples/ex-091-02-live-binding.js` |
| ex-091-03 | A module is evaluated once | console | `examples/ex-091-03-runs-once.js` |
| ex-091-04 | Loading modules on demand | console | `examples/ex-091-04-dynamic.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-091-a** (type A): The formatter is undefined · `exercises/exercise-091-a-default-vs-named/`
- **exercise-091-b** (type B): A validation module · `exercises/exercise-091-b-validation-module/`
- **exercise-091-c** (type C): Two modules that depend on each other in one direction · `exercises/exercise-091-c-module-graph/`

## Debugging investigation

`debugging/debug-091-import-copy-not-live/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
