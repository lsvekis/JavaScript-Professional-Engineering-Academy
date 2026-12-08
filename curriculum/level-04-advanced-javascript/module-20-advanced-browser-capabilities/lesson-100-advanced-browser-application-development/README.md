# Lesson 100: Advanced browser application development

Level 4 (Advanced JavaScript) · Module 20: Advanced Browser Capabilities · about 60 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-100-advanced-browser-application-development/

## Objective

Combine browser capabilities into a robust app: feature detection and progressive enhancement, debounced and cancellable requests, performance measurement, global error handling and cleanup.

## Prerequisites

- Lesson 85: Network failures, cancellation and retries
- Lesson 96: Canvas and graphical applications
- Lesson 97: Web Workers
- Lesson 99: Service workers and offline applications

## Summary

- Detect features and enhance progressively.
- Debounce input and cancel outdated requests.
- Measure performance and handle errors globally.
- Clean up listeners, timers, workers and requests.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-100-01 | A debounced, cancellable search | browser page | `examples/ex-100-01-debounce-abort.js`, `examples/ex-100-01-debounce-abort.html` |
| ex-100-02 | Measuring with the Performance API | browser page | `examples/ex-100-02-measure.js`, `examples/ex-100-02-measure.html` |
| ex-100-03 | Global error handling | browser page | `examples/ex-100-03-global-errors.js`, `examples/ex-100-03-global-errors.html` |
| ex-100-04 | One signal to clean up everything | browser page | `examples/ex-100-04-cleanup.js`, `examples/ex-100-04-cleanup.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-100-a** (type A): Old results overwrite new ones · `exercises/exercise-100-a-stale-results/`
- **exercise-100-b** (type B): Write debounce · `exercises/exercise-100-b-debounce-fn/`
- **exercise-100-c** (type C): A complete product search · `exercises/exercise-100-c-product-search-app/`

## Debugging investigation

`debugging/debug-100-listener-leak-on-reopen/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
