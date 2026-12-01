# Lesson 63: Native browser validation

Level 3 (Interactive Web Applications) · Module 13: Forms and Validation · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-063-native-browser-validation/

## Objective

Use HTML validation attributes, read the validity state and checkValidity from JavaScript, and style and report invalid fields.

## Prerequisites

- Lesson 62: Input events and form submission

## Summary

- HTML attributes describe validation rules.
- The browser blocks invalid submissions before submit fires.
- checkValidity and validity flags expose the result to JavaScript.
- Client checks help people; the server must still validate.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-063-01 | Reading validity flags | browser page | `examples/ex-063-01-flags.js`, `examples/ex-063-01-flags.html` |
| ex-063-02 | Patterns and lengths | browser page | `examples/ex-063-02-pattern.js`, `examples/ex-063-02-pattern.html` |
| ex-063-03 | Blocking submission | browser page | `examples/ex-063-03-form-check.js`, `examples/ex-063-03-form-check.html` |
| ex-063-04 | Styling from validity | browser page | `examples/ex-063-04-css-state.js`, `examples/ex-063-04-css-state.html`, `examples/ex-063-04-css-state.css` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-063-a** (type A): Make the field required · `exercises/exercise-063-a-required-attribute/`
- **exercise-063-b** (type B): Explain the problem · `exercises/exercise-063-b-explain-error/`
- **exercise-063-c** (type C): An error summary · `exercises/exercise-063-c-error-summary/`

## Debugging investigation

`debugging/debug-063-zero-quantity-accepted/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
