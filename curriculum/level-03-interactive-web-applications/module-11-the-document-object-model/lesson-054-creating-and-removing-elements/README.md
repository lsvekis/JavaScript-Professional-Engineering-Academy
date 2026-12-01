# Lesson 54: Creating and removing elements

Level 3 (Interactive Web Applications) · Module 11: The Document Object Model · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-054-creating-and-removing-elements/

## Objective

Create elements with createElement, insert them with append, prepend, before and after, remove them, re-render lists from data, and clone templates.

## Prerequisites

- Lesson 53: Reading and changing content
- Lesson 32: map and transformations

## Summary

- createElement makes an element; append, prepend, before and after insert it.
- remove() takes an element out of the page.
- Render lists from data with replaceChildren to avoid duplicates.
- Templates keep reusable markup in HTML.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-054-01 | Create and append | browser page | `examples/ex-054-01-append.js`, `examples/ex-054-01-append.html` |
| ex-054-02 | Render a list from data | browser page | `examples/ex-054-02-render-array.js`, `examples/ex-054-02-render-array.html` |
| ex-054-03 | Remove elements | browser page | `examples/ex-054-03-remove.js`, `examples/ex-054-03-remove.html` |
| ex-054-04 | Insert in the right place | browser page | `examples/ex-054-04-positions.js`, `examples/ex-054-04-positions.html` |
| ex-054-05 | Clone a template | browser page | `examples/ex-054-05-template.js`, `examples/ex-054-05-template.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-054-a** (type A): Add the missing item · `exercises/exercise-054-a-add-the-item/`
- **exercise-054-b** (type B): Render the team · `exercises/exercise-054-b-render-names/`
- **exercise-054-c** (type C): Re-render the to-do list · `exercises/exercise-054-c-render-todos/`

## Debugging investigation

`debugging/debug-054-list-duplicates-on-render/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
