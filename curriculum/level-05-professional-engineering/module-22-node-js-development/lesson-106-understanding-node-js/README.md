# Lesson 106: Understanding Node.js

Level 5 (Professional JavaScript Engineering) · Module 22: Node.js Development · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-106-understanding-node-js/

## Objective

Explain what Node.js is, how it differs from the browser, how its event loop handles input and output without blocking, and what the process object provides.

## Prerequisites

- Lesson 80: The event loop and task queues
- Lesson 105: npm, package.json and project dependencies

## Summary

- Node.js runs JavaScript outside the browser with V8.
- There is no DOM; there are modules for files, networks and processes.
- process gives argv, env, cwd and standard streams.
- I/O does not block; CPU-heavy work does.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-106-01 | Which runtime am I in? | console | `examples/ex-106-01-runtime-detect.js` |
| ex-106-02 | Reading a file does not block | console | `examples/ex-106-02-non-blocking.js` |
| ex-106-03 | Command-line arguments | console | `examples/ex-106-03-argv.js` |
| ex-106-04 | Writing to standard output | console | `examples/ex-106-04-stdout.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-106-a** (type A): Order of events · `exercises/exercise-106-a-order-of-events/`
- **exercise-106-b** (type B): Parse command-line arguments · `exercises/exercise-106-b-parse-args/`
- **exercise-106-c** (type C): A file statistics script · `exercises/exercise-106-c-line-stats/`

## Debugging investigation

`debugging/debug-106-argv-offset/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
