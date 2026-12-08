# Lesson 76: Synchronous and asynchronous execution

Level 4 (Advanced JavaScript) · Module 16: Asynchronous Programming · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-076-synchronous-and-asynchronous-execution/

## Objective

Explain the difference between synchronous and asynchronous code, predict the order of output when work is scheduled for later, and recognise code that blocks the page.

## Prerequisites

- Lesson 50: Understanding execution contexts
- Lesson 56: Event listeners

## Summary

- Synchronous code runs line by line; asynchronous work finishes later.
- setTimeout schedules a callback and the program continues.
- Values produced later are not available on the next line.
- Long synchronous work blocks the single JavaScript thread.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-076-01 | Sync and async output order | console | `examples/ex-076-01-order.js` |
| ex-076-02 | A value that is not ready yet | console | `examples/ex-076-02-not-ready.js` |
| ex-076-03 | Blocking work delays everything | console | `examples/ex-076-03-blocking.js` |
| ex-076-04 | A first network request | console | `examples/ex-076-04-fetch-preview.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-076-a** (type A): The total is always zero · `exercises/exercise-076-a-use-too-early/`
- **exercise-076-b** (type B): A three-step countdown · `exercises/exercise-076-b-countdown/`
- **exercise-076-c** (type C): Loading, then the result · `exercises/exercise-076-c-loading-message/`

## Debugging investigation

`debugging/debug-076-greeting-too-early/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
