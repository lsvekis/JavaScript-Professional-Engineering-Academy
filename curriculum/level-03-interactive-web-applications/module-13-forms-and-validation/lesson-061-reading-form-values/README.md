# Lesson 61: Reading form values

Level 3 (Interactive Web Applications) · Module 13: Forms and Validation · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-061-reading-form-values/

## Objective

Read text, number, select, checkbox and radio values, convert them to the right types, and collect a whole form with FormData.

## Prerequisites

- Lesson 60: Building interactive components
- Lesson 14: Switch statements and conditional expressions

## Summary

- Form values are strings; convert numbers on read.
- Checkboxes and radios report checked; value is their label.
- form.elements finds controls by name.
- FormData collects a whole form; unchecked and disabled fields are left out.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-061-01 | Values are strings | browser page | `examples/ex-061-01-strings-not-numbers.js`, `examples/ex-061-01-strings-not-numbers.html` |
| ex-061-02 | Checkboxes, radios and selects | browser page | `examples/ex-061-02-choices.js`, `examples/ex-061-02-choices.html` |
| ex-061-03 | Collecting a form with FormData | browser page | `examples/ex-061-03-formdata.js`, `examples/ex-061-03-formdata.html` |
| ex-061-04 | Several checkboxes with one name | browser page | `examples/ex-061-04-getall.js`, `examples/ex-061-04-getall.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-061-a** (type A): The total is 1020 · `exercises/exercise-061-a-add-two-fields/`
- **exercise-061-b** (type B): Read an order form · `exercises/exercise-061-b-read-order/`
- **exercise-061-c** (type C): A complete form reader · `exercises/exercise-061-c-form-to-object/`

## Debugging investigation

`debugging/debug-061-always-subscribed/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
