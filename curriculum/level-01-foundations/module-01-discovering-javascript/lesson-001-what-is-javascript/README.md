# Lesson 1: What JavaScript is and where it runs

Level 1 (JavaScript Foundations) · Module 1: Discovering JavaScript · about 35 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-001-what-is-javascript/

## Objective

Explain what JavaScript is, name the places it runs (browsers, Node.js and other hosts) and run your first lines of JavaScript in a safe environment.

## Prerequisites

- None. A modern browser is all you need.

## Summary

- JavaScript is a language; an engine runs it.
- The host (browser, Node.js, worker) decides what extra features exist, such as `document` or file access.
- `console.log` prints values; text in quotes is printed as written, expressions are calculated first.
- Lesson code runs in a sandbox, so experimenting is safe.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-001-01 | Your first output | console | `examples/ex-001-01-first-output.js` |
| ex-001-02 | JavaScript calculates | console | `examples/ex-001-02-javascript-calculates.js` |
| ex-001-03 | One language, many hosts | console | `examples/ex-001-03-same-language-everywhere.js` |
| ex-001-04 | JavaScript changes a page | browser page | `examples/ex-001-04-javascript-changes-a-page.js`, `examples/ex-001-04-javascript-changes-a-page.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-001-a** (type A): Change the message · `exercises/exercise-001-a-change-the-message/`
- **exercise-001-b** (type B): Complete the ticket total · `exercises/exercise-001-b-ticket-total/`
- **exercise-001-c** (type C): Print a café receipt · `exercises/exercise-001-c-cafe-receipt/`

## Debugging investigation

`debugging/debug-001-welcome-banner-missing/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
