# Lesson 128: Designing application architecture

Level 6 (Application Development Mastery) · Module 26: Professional Application Design · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-128-designing-application-architecture/

## Objective

Design an application architecture: layers and components, data flow, dependency direction, client and server responsibilities, and recording decisions in architecture decision records.

## Prerequisites

- Lesson 127: Defining acceptance criteria
- Lesson 94: Design patterns and reusable services

## Summary

- Architecture defines components, responsibilities and interactions.
- Layer the code and point dependencies inward.
- Keep trusted rules on the server.
- Record big decisions as ADRs.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-128-01 | Checking dependency direction | console | `examples/ex-128-01-layer-check.js` |
| ex-128-02 | Client or server? | console | `examples/ex-128-02-responsibilities.js` |
| ex-128-03 | An architecture decision record | console | `examples/ex-128-03-adr.js` |
| ex-128-04 | Tracing a data flow | console | `examples/ex-128-04-data-flow.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-128-a** (type A): Move the rule out of the UI · `exercises/exercise-128-a-move-rule/`
- **exercise-128-b** (type B): Enforce dependency rules · `exercises/exercise-128-b-dependency-rules/`
- **exercise-128-c** (type C): Find dependency cycles · `exercises/exercise-128-c-cycle-finder/`

## Debugging investigation

`debugging/debug-128-client-only-rule/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
