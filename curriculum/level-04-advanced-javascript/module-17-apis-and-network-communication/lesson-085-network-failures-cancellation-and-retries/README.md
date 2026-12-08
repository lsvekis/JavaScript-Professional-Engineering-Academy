# Lesson 85: Network failures, cancellation and retries

Level 4 (Advanced JavaScript) · Module 17: APIs and Network Communication · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-085-network-failures-cancellation-and-retries/

## Objective

Handle network failures, cancel requests with AbortController, add timeouts, retry temporary failures with backoff, and ignore stale responses.

## Prerequisites

- Lesson 84: POST requests and data submission
- Lesson 80: The event loop and task queues

## Summary

- Network errors reject; error statuses resolve with ok false.
- AbortController cancels requests and builds timeouts.
- Retry only temporary failures of idempotent requests, with backoff.
- Abort or ignore stale responses to avoid race conditions.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-085-01 | Three kinds of failure | console | `examples/ex-085-01-kinds.js` |
| ex-085-02 | A request with a timeout | console | `examples/ex-085-02-timeout.js` |
| ex-085-03 | Retrying with backoff | console | `examples/ex-085-03-retry.js` |
| ex-085-04 | Ignoring stale search results | console | `examples/ex-085-04-stale.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-085-a** (type A): Every search after the first is cancelled · `exercises/exercise-085-a-reused-controller/`
- **exercise-085-b** (type B): Decide what to retry · `exercises/exercise-085-b-should-retry/`
- **exercise-085-c** (type C): A resilient getJSON · `exercises/exercise-085-c-resilient-get/`

## Debugging investigation

`debugging/debug-085-retry-everything/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
