# Lesson 97: Web Workers

Level 4 (Advanced JavaScript) · Module 20: Advanced Browser Capabilities · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-097-web-workers/

## Objective

Run heavy work in Web Workers: create workers, exchange messages, wrap them in promises, handle errors, and understand structured cloning and transfer.

## Prerequisites

- Lesson 80: The event loop and task queues
- Lesson 78: Promises

## Summary

- Workers run code on a background thread.
- Communicate with postMessage and message events.
- Data is copied by structured clone or transferred.
- Workers cannot touch the DOM; the page renders results.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-097-01 | A worker round trip | browser page | `examples/ex-097-01-first-worker.js`, `examples/ex-097-01-first-worker.html` |
| ex-097-02 | Messages are copies | browser page | `examples/ex-097-02-clone.js`, `examples/ex-097-02-clone.html` |
| ex-097-03 | A promise-based worker client | browser page | `examples/ex-097-03-rpc.js`, `examples/ex-097-03-rpc.html` |
| ex-097-04 | Transferring a buffer | browser page | `examples/ex-097-04-transfer.js`, `examples/ex-097-04-transfer.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-097-a** (type A): The worker cannot update the page · `exercises/exercise-097-a-dom-in-worker/`
- **exercise-097-b** (type B): Wrap a worker in a promise · `exercises/exercise-097-b-worker-promise/`
- **exercise-097-c** (type C): A grayscale filter in a worker · `exercises/exercise-097-c-image-filter-worker/`

## Debugging investigation

`debugging/debug-097-worker-reply-mixup/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
