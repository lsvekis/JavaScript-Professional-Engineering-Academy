# Lesson 75: Building maintainable browser applications

Level 3 (Interactive Web Applications) · Module 15: Interactive Application Architecture · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-075-building-maintainable-browser-applications/

## Objective

Organise a complete browser application with configuration, a store, pure logic, components, persistence and error handling, and apply a maintainability checklist.

## Prerequisites

- Lesson 74: Filtering, searching and pagination
- Lesson 71: Separating data, logic and presentation
- Lesson 72: Reusable UI components
- Lesson 73: State-driven rendering

## Summary

- Structure apps into config, state, logic, components, persistence and start-up.
- Inject dependencies so parts can be tested and replaced.
- Version stored data and fail gracefully.
- Names, small functions and one consistent style make code easy to change.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-075-01 | The shape of a small app | browser page | `examples/ex-075-01-structure.js`, `examples/ex-075-01-structure.html` |
| ex-075-02 | Testing with fake dependencies | browser page | `examples/ex-075-02-fake-deps.js`, `examples/ex-075-02-fake-deps.html` |
| ex-075-03 | Versioned data and migration | browser page | `examples/ex-075-03-migration.js`, `examples/ex-075-03-migration.html` |
| ex-075-04 | Failing gracefully | browser page | `examples/ex-075-04-errors.js`, `examples/ex-075-04-errors.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-075-a** (type A): Name the magic numbers · `exercises/exercise-075-a-magic-numbers/`
- **exercise-075-b** (type B): Inject the storage · `exercises/exercise-075-b-inject-storage/`
- **exercise-075-c** (type C): A complete mini app · `exercises/exercise-075-c-mini-app/`

## Debugging investigation

`debugging/debug-075-hidden-global-dependency/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
