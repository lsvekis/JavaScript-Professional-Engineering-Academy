# Lesson 59: Event delegation

Level 3 (Interactive Web Applications) · Module 12: Events and Interaction · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-059-event-delegation/

## Objective

Handle events for many (and future) child elements with one listener on a parent, using event.target.closest and data attributes.

## Prerequisites

- Lesson 58: Event bubbling and capturing
- Lesson 55: Updating styles, attributes and classes

## Summary

- Delegation puts one listener on a parent for many children.
- closest finds the relevant element from event.target.
- It works for children added later.
- data- attributes carry ids and actions to the shared handler.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-059-01 | One listener for a list | browser page | `examples/ex-059-01-delegated-list.js`, `examples/ex-059-01-delegated-list.html` |
| ex-059-02 | Works for new elements | browser page | `examples/ex-059-02-future-items.js`, `examples/ex-059-02-future-items.html` |
| ex-059-03 | Routing with data-action | browser page | `examples/ex-059-03-actions.js`, `examples/ex-059-03-actions.html` |
| ex-059-04 | Staying inside the container | browser page | `examples/ex-059-04-contains-check.js`, `examples/ex-059-04-contains-check.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-059-a** (type A): Clicks on the badge · `exercises/exercise-059-a-target-vs-closest/`
- **exercise-059-b** (type B): Delegated delete buttons · `exercises/exercise-059-b-delete-buttons/`
- **exercise-059-c** (type C): A star rating · `exercises/exercise-059-c-rating-widget/`

## Debugging investigation

`debugging/debug-059-new-rows-ignore-clicks/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
