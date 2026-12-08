# Lesson 124: Measuring JavaScript performance

Level 5 (Professional JavaScript Engineering) · Module 25: Security and Performance · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-124-measuring-javascript-performance/

## Objective

Measure performance reliably: performance.now, marks and measures, repeated runs with median and percentiles, Core Web Vitals, and budgets that catch regressions.

## Prerequisites

- Lesson 123: Secrets, permissions and dependency security
- Lesson 102: Browser developer tools

## Summary

- Measure first; optimise what the numbers show.
- Repeat runs and use median and percentiles.
- Know LCP, INP and CLS for web pages.
- Enforce budgets automatically.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-124-01 | Median and percentiles | console | `examples/ex-124-01-stats.js` |
| ex-124-02 | A fair micro-benchmark | console | `examples/ex-124-02-benchmark.js` |
| ex-124-03 | Marks and measures | console | `examples/ex-124-03-marks.js` |
| ex-124-04 | Checking a performance budget | console | `examples/ex-124-04-budgets.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-124-a** (type A): Median, not mean · `exercises/exercise-124-a-median-not-mean/`
- **exercise-124-b** (type B): A percentile function · `exercises/exercise-124-b-percentile/`
- **exercise-124-c** (type C): Instrument a function · `exercises/exercise-124-c-timing-wrapper/`

## Debugging investigation

`debugging/debug-124-timer-outside/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
