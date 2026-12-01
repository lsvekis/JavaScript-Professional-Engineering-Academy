# Lesson 65: Accessible form feedback

Level 3 (Interactive Web Applications) · Module 13: Forms and Validation · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-065-accessible-form-feedback/

## Objective

Show validation feedback that everyone can perceive: visible text messages linked with aria-describedby, aria-invalid, focus management and live regions.

## Prerequisites

- Lesson 64: Custom validation rules

## Summary

- Errors must be text, not only colour.
- Link messages with aria-describedby and mark fields with aria-invalid.
- Move focus to the first problem or an error summary.
- Use live regions that already exist for dynamic messages.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-065-01 | A linked error message | browser page | `examples/ex-065-01-show-error.js`, `examples/ex-065-01-show-error.html`, `examples/ex-065-01-show-error.css` |
| ex-065-02 | Focus the first problem | browser page | `examples/ex-065-02-focus-first.js`, `examples/ex-065-02-focus-first.html` |
| ex-065-03 | Announcing results | browser page | `examples/ex-065-03-live-status.js`, `examples/ex-065-03-live-status.html` |
| ex-065-04 | An error summary | browser page | `examples/ex-065-04-summary.js`, `examples/ex-065-04-summary.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-065-a** (type A): A field without a label · `exercises/exercise-065-a-label-the-field/`
- **exercise-065-b** (type B): Accessible error helper · `exercises/exercise-065-b-set-error/`
- **exercise-065-c** (type C): Accessible form submission · `exercises/exercise-065-c-accessible-submit/`

## Debugging investigation

`debugging/debug-065-error-not-linked/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
