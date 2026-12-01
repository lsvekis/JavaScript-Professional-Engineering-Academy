# Lesson 60: Building interactive components

Level 3 (Interactive Web Applications) · Module 12: Events and Interaction · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-060-building-interactive-components/

## Objective

Build small interactive components that keep their state in variables, update the DOM from that state, and expose correct ARIA attributes.

## Prerequisites

- Lesson 59: Event delegation
- Lesson 55: Updating styles, attributes and classes

## Summary

- Components keep state, listen for events and render their own markup.
- Query inside the root so instances stay independent.
- Keep ARIA attributes in step with what is shown.
- Expose a small API and custom events instead of reaching into the page.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-060-01 | An accordion | browser page | `examples/ex-060-01-accordion.js`, `examples/ex-060-01-accordion.html` |
| ex-060-02 | Tabs driven by state | browser page | `examples/ex-060-02-tabs.js`, `examples/ex-060-02-tabs.html` |
| ex-060-03 | Two independent counters | browser page | `examples/ex-060-03-two-instances.js`, `examples/ex-060-03-two-instances.html` |
| ex-060-04 | Announcing changes with CustomEvent | browser page | `examples/ex-060-04-custom-event.js`, `examples/ex-060-04-custom-event.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-060-a** (type A): Keep components separate · `exercises/exercise-060-a-scoped-query/`
- **exercise-060-b** (type B): A disclosure widget · `exercises/exercise-060-b-disclosure/`
- **exercise-060-c** (type C): A quantity stepper component · `exercises/exercise-060-c-quantity-stepper/`

## Debugging investigation

`debugging/debug-060-two-tabs-selected/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
