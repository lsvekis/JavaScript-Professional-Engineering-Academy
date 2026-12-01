# Lesson 70: IndexedDB fundamentals

Level 3 (Interactive Web Applications) · Module 14: State and Persistence · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-070-indexeddb-fundamentals/

## Objective

Open an IndexedDB database, create object stores and indexes, and add, read, query and delete records inside transactions, wrapped in promises.

## Prerequisites

- Lesson 69: JSON serialization
- Lesson 56: Event listeners

## Summary

- IndexedDB stores structured data in the browser, asynchronously.
- Stores and indexes are created in onupgradeneeded.
- All work happens in transactions; readwrite must be requested.
- Wrap requests in promises to use async/await.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-070-01 | Open, create and write | browser page | `examples/ex-070-01-open-and-put.js`, `examples/ex-070-01-open-and-put.html` |
| ex-070-02 | Wrapping requests in promises | browser page | `examples/ex-070-02-promise-wrapper.js`, `examples/ex-070-02-promise-wrapper.html` |
| ex-070-03 | Querying by an index | browser page | `examples/ex-070-03-index-query.js`, `examples/ex-070-03-index-query.html` |
| ex-070-04 | Read-only means read-only | browser page | `examples/ex-070-04-readonly-error.js`, `examples/ex-070-04-readonly-error.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-070-a** (type A): The note is not saved · `exercises/exercise-070-a-readwrite-mode/`
- **exercise-070-b** (type B): Read every record · `exercises/exercise-070-b-read-all/`
- **exercise-070-c** (type C): A notes repository · `exercises/exercise-070-c-notes-repository/`

## Debugging investigation

`debugging/debug-070-count-before-save/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
