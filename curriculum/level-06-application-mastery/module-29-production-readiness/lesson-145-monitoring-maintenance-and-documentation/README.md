# Lesson 145: Monitoring, maintenance and documentation

Level 6 (Application Development Mastery) · Module 29: Production Readiness · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-145-monitoring-maintenance-and-documentation/

## Objective

Keep an application healthy: write structured logs, track metrics such as error rate and latency percentiles, alert on symptoms users feel, maintain dependencies and technical debt, and document the system with READMEs, API docs, runbooks and changelogs.

## Prerequisites

- Lesson 144: Deployment and continuous integration
- Lesson 124: Measuring JavaScript performance

## Summary

- Log structured JSON with correlation ids and no secrets.
- Track error rates and latency percentiles.
- Alert on user-facing symptoms over windows.
- Maintain dependencies, debt lists, runbooks, READMEs and changelogs.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-145-01 | Averages hide slow requests | console | `examples/ex-145-01-percentiles.js` |
| ex-145-02 | A structured logger with redaction and correlation ids | console | `examples/ex-145-02-logger.js` |
| ex-145-03 | Alerting on error rate over a window | console | `examples/ex-145-03-alert.js` |
| ex-145-04 | Generating docs from JSDoc comments | console | `examples/ex-145-04-docs.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-145-a** (type A): The average that hides the outage · `exercises/exercise-145-a-average-hides/`
- **exercise-145-b** (type B): Generate a changelog · `exercises/exercise-145-b-changelog/`
- **exercise-145-c** (type C): A service level report · `exercises/exercise-145-c-slo-report/`

## Debugging investigation

`debugging/debug-145-percentile-unsorted/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
