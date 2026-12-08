# Lesson 139: Debugging and refactoring with AI

Level 6 (Application Development Mastery) · Module 28: AI-Assisted JavaScript Development · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-139-debugging-and-refactoring-with-ai/

## Objective

Debug and refactor with AI help: build minimal reproductions, share precise evidence, evaluate suggested causes, protect behaviour with characterisation tests, and refactor in small verified steps.

## Prerequisites

- Lesson 138: Reviewing and verifying AI-generated code
- Lesson 117: Integration testing

## Summary

- Minimise the reproduction and share exact evidence.
- Treat suggested causes as hypotheses and test them.
- Record behaviour with characterisation tests before refactoring.
- Refactor in small verified steps; watch for silent behaviour changes.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-139-01 | Shrinking a failing input | console | `examples/ex-139-01-minimise.js` |
| ex-139-02 | Asking for help with the evidence | console | `examples/ex-139-02-ask-explain.js` |
| ex-139-03 | Characterisation tests before a refactor | console | `examples/ex-139-03-characterise.js` |
| ex-139-04 | Testing hypotheses one at a time | console | `examples/ex-139-04-hypotheses.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-139-a** (type A): A refactor that changed behaviour · `exercises/exercise-139-a-nullish-refactor/`
- **exercise-139-b** (type B): Record and compare behaviour · `exercises/exercise-139-b-record-behaviour/`
- **exercise-139-c** (type C): A debugging session tracker · `exercises/exercise-139-c-debug-session/`

## Debugging investigation

`debugging/debug-139-mutating-refactor/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
