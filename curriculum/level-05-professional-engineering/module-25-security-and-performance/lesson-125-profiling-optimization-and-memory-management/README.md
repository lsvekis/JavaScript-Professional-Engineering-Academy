# Lesson 125: Profiling, optimization and memory management

Level 5 (Professional JavaScript Engineering) · Module 25: Security and Performance · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-125-profiling-optimization-and-memory-management/

## Objective

Profile and optimise: choose better algorithms and data structures, cache and memoise wisely, debounce and batch work, avoid layout thrashing, and find and fix memory leaks.

## Prerequisites

- Lesson 124: Measuring JavaScript performance

## Summary

- Profile, then fix the hottest path.
- Better algorithms and data structures win most.
- Cache with limits; debounce and batch work.
- Clean up listeners and timers to avoid leaks.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-125-01 | From O(n²) to O(n) | console | `examples/ex-125-01-big-o.js` |
| ex-125-02 | A bounded LRU cache | console | `examples/ex-125-02-lru-cache.js` |
| ex-125-03 | Debouncing a search box | console | `examples/ex-125-03-debounce.js` |
| ex-125-04 | A leak and its fix | console | `examples/ex-125-04-leak.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-125-a** (type A): Look up with a Map · `exercises/exercise-125-a-lookup-map/`
- **exercise-125-b** (type B): A memoize helper · `exercises/exercise-125-b-memoize/`
- **exercise-125-c** (type C): Avoid layout thrashing · `exercises/exercise-125-c-batch-dom/`

## Debugging investigation

`debugging/debug-125-interval-leak/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
