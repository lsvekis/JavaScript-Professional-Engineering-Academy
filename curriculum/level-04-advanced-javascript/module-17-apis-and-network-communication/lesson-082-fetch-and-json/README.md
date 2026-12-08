# Lesson 82: Fetch and JSON

Level 4 (Advanced JavaScript) · Module 17: APIs and Network Communication · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-082-fetch-and-json/

## Objective

Use fetch to load JSON, read response bodies with json() and text(), check res.ok, and write a reusable getJSON helper with clear errors.

## Prerequisites

- Lesson 81: HTTP fundamentals

## Summary

- fetch resolves with a Response; read the body with json() or text().
- fetch does not reject for error statuses, so check res.ok.
- Invalid JSON makes res.json() reject with a SyntaxError.
- A getJSON helper keeps fetch code short and errors clear.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-082-01 | Loading a JSON list | console | `examples/ex-082-01-json.js` |
| ex-082-02 | Errors are responses too | console | `examples/ex-082-02-not-ok.js` |
| ex-082-03 | A reusable getJSON helper | console | `examples/ex-082-03-get-json.js` |
| ex-082-04 | When the body is not JSON | console | `examples/ex-082-04-bad-json.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-082-a** (type A): The list has no length · `exercises/exercise-082-a-missing-second-await/`
- **exercise-082-b** (type B): Write getJSON · `exercises/exercise-082-b-get-json-helper/`
- **exercise-082-c** (type C): A low-stock report · `exercises/exercise-082-c-low-stock/`

## Debugging investigation

`debugging/debug-082-error-body-as-data/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
