# Lesson 147: Building a complete application

Level 6 (Application Development Mastery) · Module 30: Professional Portfolio Development · about 60 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-147-building-a-complete-application/

## Objective

Build a complete application in vertical slices: wire UI, state, services and storage for one feature end to end, then repeat; keep layers separate, handle errors and loading states, and commit working increments.

## Prerequisites

- Lesson 146: Selecting a portfolio project
- Lesson 133: Repository and service layers

## Summary

- Build features as vertical slices through every layer.
- Keep UI, services and storage separate.
- Show loading, success and error states.
- Test each slice and commit small working increments.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-147-01 | One complete slice | console | `examples/ex-147-01-slice.js` |
| ex-147-02 | Loading, success and error states | console | `examples/ex-147-02-async-states.js` |
| ex-147-03 | Wiring the slice to the page | browser page | `examples/ex-147-03-full-ui.js`, `examples/ex-147-03-full-ui.html` |
| ex-147-04 | Small commits with clear messages | console | `examples/ex-147-04-commits.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-147-a** (type A): The empty screen · `exercises/exercise-147-a-missing-loading/`
- **exercise-147-b** (type B): A notes slice · `exercises/exercise-147-b-notes-slice/`
- **exercise-147-c** (type C): A small inventory application · `exercises/exercise-147-c-inventory-app/`

## Debugging investigation

`debugging/debug-147-stale-render/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
