# Lesson 62: Input events and form submission

Level 3 (Interactive Web Applications) · Module 13: Forms and Validation · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-062-input-events-and-form-submission/

## Objective

Choose between input, change and submit events, handle form submission with preventDefault, and reset forms safely.

## Prerequisites

- Lesson 61: Reading form values
- Lesson 57: Event objects

## Summary

- input fires on every edit; change fires when the edit is committed.
- Listen for submit on the form and call preventDefault.
- requestSubmit simulates a real submission; buttons default to submit.
- reset returns a form to its initial values.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-062-01 | Live character count | browser page | `examples/ex-062-01-char-count.js`, `examples/ex-062-01-char-count.html` |
| ex-062-02 | input versus change | browser page | `examples/ex-062-02-input-vs-change.js`, `examples/ex-062-02-input-vs-change.html` |
| ex-062-03 | Handling submit | browser page | `examples/ex-062-03-submit.js`, `examples/ex-062-03-submit.html` |
| ex-062-04 | Which button submitted? | browser page | `examples/ex-062-04-submitter.js`, `examples/ex-062-04-submitter.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-062-a** (type A): The form reloads the page · `exercises/exercise-062-a-stop-reload/`
- **exercise-062-b** (type B): Live filter · `exercises/exercise-062-b-live-filter/`
- **exercise-062-c** (type C): A comment form · `exercises/exercise-062-c-comment-form/`

## Debugging investigation

`debugging/debug-062-enter-key-ignored/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
