# Lesson 55: Updating styles, attributes and classes

Level 3 (Interactive Web Applications) · Module 11: The Document Object Model · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-055-updating-styles-attributes-and-classes/

## Objective

Add, remove and toggle classes, read and set attributes and data-* values, set inline styles sparingly, and keep ARIA attributes in sync with the visual state.

## Prerequisites

- Lesson 54: Creating and removing elements

## Summary

- classList manages classes; CSS decides the look.
- getAttribute/setAttribute work with any attribute; dataset reads data-*.
- Boolean attributes are on whenever present.
- Keep ARIA state in sync with visual state.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-055-01 | Classes | browser page | `examples/ex-055-01-classlist.js`, `examples/ex-055-01-classlist.html`, `examples/ex-055-01-classlist.css` |
| ex-055-02 | Attributes | browser page | `examples/ex-055-02-attributes.js`, `examples/ex-055-02-attributes.html` |
| ex-055-03 | data-* attributes | browser page | `examples/ex-055-03-dataset.js`, `examples/ex-055-03-dataset.html` |
| ex-055-04 | Inline style and computed style | browser page | `examples/ex-055-04-computed.js`, `examples/ex-055-04-computed.html`, `examples/ex-055-04-computed.css` |
| ex-055-05 | Keep ARIA in sync | browser page | `examples/ex-055-05-aria.js`, `examples/ex-055-05-aria.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-055-a** (type A): Fix the class name · `exercises/exercise-055-a-fix-class-name/`
- **exercise-055-b** (type B): Flag expensive items · `exercises/exercise-055-b-flag-expensive/`
- **exercise-055-c** (type C): Tab switcher · `exercises/exercise-055-c-tab-switcher/`

## Debugging investigation

`debugging/debug-055-button-stays-disabled/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
