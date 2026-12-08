# Lesson 94: Design patterns and reusable services

Level 4 (Advanced JavaScript) · Module 19: Modules and Application Architecture · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-094-design-patterns-and-reusable-services/

## Objective

Apply common design patterns (factory, observer, strategy, adapter, singleton module) and build reusable services with injected dependencies.

## Prerequisites

- Lesson 89: Composition versus inheritance
- Lesson 91: ES module imports and exports
- Lesson 82: Fetch and JSON

## Summary

- Patterns give names to proven solutions.
- Factory, observer, strategy and adapter solve common problems.
- Services wrap one capability behind a small API.
- Inject dependencies so services can be reused and tested.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-094-01 | Strategy: swappable pricing rules | console | `examples/ex-094-01-strategy.js` |
| ex-094-02 | Observer with unsubscribe | console | `examples/ex-094-02-observer.js` |
| ex-094-03 | Adapter: one shape for two sources | console | `examples/ex-094-03-adapter.js` |
| ex-094-04 | A reusable service with injected dependencies | console | `examples/ex-094-04-service.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-094-a** (type A): The test hits the real clock · `exercises/exercise-094-a-hard-coded-dependency/`
- **exercise-094-b** (type B): A shape factory · `exercises/exercise-094-b-shape-factory/`
- **exercise-094-c** (type C): A weather service · `exercises/exercise-094-c-weather-service/`

## Debugging investigation

`debugging/debug-094-listener-never-removed/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
