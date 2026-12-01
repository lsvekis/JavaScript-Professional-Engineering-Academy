# Lesson 67: Rendering interfaces from state

Level 3 (Interactive Web Applications) · Module 14: State and Persistence · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-067-rendering-interfaces-from-state/

## Objective

Write render functions that build the interface from state, re-render after every change, and escape user content safely.

## Prerequisites

- Lesson 66: Understanding application state
- Lesson 54: Creating and removing elements

## Summary

- Render functions build the interface from state.
- Event → update state → render.
- replaceChildren avoids duplicates.
- Use textContent for user data, or escape every value.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-067-01 | Event → update → render | browser page | `examples/ex-067-01-render-loop.js`, `examples/ex-067-01-render-loop.html` |
| ex-067-02 | Safe rendering of user text | browser page | `examples/ex-067-02-escape.js`, `examples/ex-067-02-escape.html` |
| ex-067-03 | Rendering derived values | browser page | `examples/ex-067-03-derived-view.js`, `examples/ex-067-03-derived-view.html` |
| ex-067-04 | Keeping elements by key | browser page | `examples/ex-067-04-keyed.js`, `examples/ex-067-04-keyed.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-067-a** (type A): Rows appear twice · `exercises/exercise-067-a-duplicated-rows/`
- **exercise-067-b** (type B): Render a cart · `exercises/exercise-067-b-render-cart/`
- **exercise-067-c** (type C): A small rendered app · `exercises/exercise-067-c-counter-app/`

## Debugging investigation

`debugging/debug-067-html-in-names/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
