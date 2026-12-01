# Lesson 53: Reading and changing content

Level 3 (Interactive Web Applications) · Module 11: The Document Object Model · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-053-reading-and-changing-content/

## Objective

Read and change element text with textContent, read input values, understand when innerHTML is appropriate, and avoid injecting untrusted HTML.

## Prerequisites

- Lesson 52: Selecting elements

## Summary

- textContent reads and writes plain text.
- Input value is always a string: convert it.
- innerHTML parses markup; never use it with untrusted text.
- innerText reflects only visible text.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-053-01 | Change text | browser page | `examples/ex-053-01-text.js`, `examples/ex-053-01-text.html` |
| ex-053-02 | textContent versus innerHTML | browser page | `examples/ex-053-02-safe-vs-html.js`, `examples/ex-053-02-safe-vs-html.html` |
| ex-053-03 | Read an input | browser page | `examples/ex-053-03-input-value.js`, `examples/ex-053-03-input-value.html` |
| ex-053-04 | textContent versus innerText | browser page | `examples/ex-053-04-visible-text.js`, `examples/ex-053-04-visible-text.html`, `examples/ex-053-04-visible-text.css` |
| ex-053-05 | Write a summary from data | browser page | `examples/ex-053-05-summary.js`, `examples/ex-053-05-summary.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-053-a** (type A): Show the greeting · `exercises/exercise-053-a-show-greeting/`
- **exercise-053-b** (type B): Order total · `exercises/exercise-053-b-order-total/`
- **exercise-053-c** (type C): Safe scoreboard · `exercises/exercise-053-c-safe-scoreboard/`

## Debugging investigation

`debugging/debug-053-total-shows-23/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
