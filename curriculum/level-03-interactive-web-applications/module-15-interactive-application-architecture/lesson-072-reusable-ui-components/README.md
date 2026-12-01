# Lesson 72: Reusable UI components

Level 3 (Interactive Web Applications) · Module 15: Interactive Application Architecture · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-072-reusable-ui-components/

## Objective

Write reusable UI components as functions that take data and options and return elements, with events reported through callbacks.

## Prerequisites

- Lesson 71: Separating data, logic and presentation
- Lesson 60: Building interactive components

## Summary

- Components are functions from data and options to elements.
- Defaults cover variations; composition builds bigger pieces.
- Callbacks report events without tying the component to a page.
- Keep components free of globals and accessible by default.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-072-01 | A product card component | browser page | `examples/ex-072-01-card.js`, `examples/ex-072-01-card.html`, `examples/ex-072-01-card.css` |
| ex-072-02 | Reporting events with callbacks | browser page | `examples/ex-072-02-callback.js`, `examples/ex-072-02-callback.html` |
| ex-072-03 | Composing components | browser page | `examples/ex-072-03-composition.js`, `examples/ex-072-03-composition.html` |
| ex-072-04 | A native custom element | browser page | `examples/ex-072-04-custom-element.js`, `examples/ex-072-04-custom-element.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-072-a** (type A): The component only works once · `exercises/exercise-072-a-global-in-component/`
- **exercise-072-b** (type B): An alert component · `exercises/exercise-072-b-alert-component/`
- **exercise-072-c** (type C): A to-do list from components · `exercises/exercise-072-c-todo-components/`

## Debugging investigation

`debugging/debug-072-shared-default-options/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
