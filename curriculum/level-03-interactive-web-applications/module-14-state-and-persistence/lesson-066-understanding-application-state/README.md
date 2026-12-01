# Lesson 66: Understanding application state

Level 3 (Interactive Web Applications) · Module 14: State and Persistence · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-066-understanding-application-state/

## Objective

Identify an application's state, keep it in one JavaScript object instead of scattered across the DOM, and change it through small, named update functions.

## Prerequisites

- Lesson 65: Accessible form feedback
- Lesson 40: Modeling real-world information

## Summary

- State is the data that decides what the app shows.
- Keep it in one object, not in the page.
- Store sources; compute derived values.
- Change state through named update functions, and notify the UI after each change.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-066-01 | The page is not the source of truth | browser page | `examples/ex-066-01-dom-as-state.js`, `examples/ex-066-01-dom-as-state.html` |
| ex-066-02 | Store sources, derive the rest | browser page | `examples/ex-066-02-derived.js`, `examples/ex-066-02-derived.html` |
| ex-066-03 | Named update functions | browser page | `examples/ex-066-03-update-functions.js`, `examples/ex-066-03-update-functions.html` |
| ex-066-04 | A tiny store with subscribers | browser page | `examples/ex-066-04-store.js`, `examples/ex-066-04-store.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-066-a** (type A): The total is out of date · `exercises/exercise-066-a-stale-total/`
- **exercise-066-b** (type B): To-do state functions · `exercises/exercise-066-b-todo-state/`
- **exercise-066-c** (type C): A store with unsubscribe · `exercises/exercise-066-c-store-unsubscribe/`

## Debugging investigation

`debugging/debug-066-count-drifts/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
