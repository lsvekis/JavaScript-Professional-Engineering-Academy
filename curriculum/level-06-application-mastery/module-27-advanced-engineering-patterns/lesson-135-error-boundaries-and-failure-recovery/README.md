# Lesson 135: Error boundaries and failure recovery

Level 6 (Application Development Mastery) · Module 27: Advanced Engineering Patterns · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-135-error-boundaries-and-failure-recovery/

## Objective

Design for failure: draw error boundaries around features, classify errors as expected or unexpected, recover with retries, fallbacks and circuit breakers, and report errors with useful context.

## Prerequisites

- Lesson 134: Dependency injection
- Lesson 85: Network failures, cancellation and retries

## Summary

- Draw error boundaries around features.
- Handle expected errors clearly; report unexpected ones.
- Retry only transient failures, with backoff and limits.
- Use timeouts, fallbacks and circuit breakers to degrade gracefully.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-135-01 | A boundary per feature | console | `examples/ex-135-01-boundary.js` |
| ex-135-02 | Expected versus unexpected errors | console | `examples/ex-135-02-classify.js` |
| ex-135-03 | Retry transient failures with backoff | console | `examples/ex-135-03-retry.js` |
| ex-135-04 | A circuit breaker | console | `examples/ex-135-04-breaker.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-135-a** (type A): One bad row stops the import · `exercises/exercise-135-a-one-bad-row/`
- **exercise-135-b** (type B): Fall back to the last good value · `exercises/exercise-135-b-fallback-cache/`
- **exercise-135-c** (type C): A resilient call helper · `exercises/exercise-135-c-resilient-call/`

## Debugging investigation

`debugging/debug-135-retry-everything/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
