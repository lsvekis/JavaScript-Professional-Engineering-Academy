# Lesson 73: State-driven rendering

Level 3 (Interactive Web Applications) · Module 15: Interactive Application Architecture · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-073-state-driven-rendering/

## Objective

Connect components to one store so every state change re-renders the views that depend on it, and keep updates predictable with actions.

## Prerequisites

- Lesson 72: Reusable UI components
- Lesson 66: Understanding application state

## Summary

- The UI is a function of state; change state, not the page.
- Actions describe changes; a pure reducer applies them.
- Views subscribe to a store and re-render.
- Side effects run outside the reducer.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-073-01 | A reducer | browser page | `examples/ex-073-01-reducer.js`, `examples/ex-073-01-reducer.html` |
| ex-073-02 | Several views, one store | browser page | `examples/ex-073-02-connected-views.js`, `examples/ex-073-02-connected-views.html` |
| ex-073-03 | Side effects in subscribers | browser page | `examples/ex-073-03-effects.js`, `examples/ex-073-03-effects.html` |
| ex-073-04 | Logging and replaying actions | browser page | `examples/ex-073-04-action-log.js`, `examples/ex-073-04-action-log.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-073-a** (type A): The reducer changes the old state · `exercises/exercise-073-a-mutating-reducer/`
- **exercise-073-b** (type B): A counter reducer · `exercises/exercise-073-b-counter-reducer/`
- **exercise-073-c** (type C): A store-driven shopping list · `exercises/exercise-073-c-store-app/`

## Debugging investigation

`debugging/debug-073-view-skips-update/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
