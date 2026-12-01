# Lesson 64: Custom validation rules

Level 3 (Interactive Web Applications) · Module 13: Forms and Validation · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-064-custom-validation-rules/

## Objective

Write custom validation as pure functions, connect them to fields with setCustomValidity, and validate rules that involve several fields.

## Prerequisites

- Lesson 63: Native browser validation
- Lesson 21: Function declarations and expressions

## Summary

- Write app-specific rules as pure validator functions.
- setCustomValidity connects a message to a field; clear it with "".
- Re-check cross-field rules when any related field changes.
- Validate again on the server.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-064-01 | Connecting a validator to a field | browser page | `examples/ex-064-01-set-custom.js`, `examples/ex-064-01-set-custom.html` |
| ex-064-02 | Matching passwords | browser page | `examples/ex-064-02-passwords.js`, `examples/ex-064-02-passwords.html` |
| ex-064-03 | A table of rules | browser page | `examples/ex-064-03-rule-table.js`, `examples/ex-064-03-rule-table.html` |
| ex-064-04 | Validators are easy to test | browser page | `examples/ex-064-04-pure-tests.js`, `examples/ex-064-04-pure-tests.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-064-a** (type A): The error never clears · `exercises/exercise-064-a-clear-the-error/`
- **exercise-064-b** (type B): Password rules · `exercises/exercise-064-b-password-strength/`
- **exercise-064-c** (type C): Check a booking · `exercises/exercise-064-c-booking-dates/`

## Debugging investigation

`debugging/debug-064-stale-confirm-error/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
