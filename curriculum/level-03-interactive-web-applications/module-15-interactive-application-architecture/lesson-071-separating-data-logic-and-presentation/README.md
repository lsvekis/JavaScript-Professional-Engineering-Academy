# Lesson 71: Separating data, logic and presentation

Level 3 (Interactive Web Applications) · Module 15: Interactive Application Architecture · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-071-separating-data-logic-and-presentation/

## Objective

Split a browser app into data, logic and presentation layers, so rules can be tested without a page and the UI can change without touching the rules.

## Prerequisites

- Lesson 70: IndexedDB fundamentals
- Lesson 67: Rendering interfaces from state

## Summary

- Split apps into data, logic and presentation.
- Logic is plain functions with no DOM access.
- Handlers connect layers: input → logic → state → render.
- Layered code is easier to test, change and reuse.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-071-01 | Tangled versus separated | browser page | `examples/ex-071-01-tangled.js`, `examples/ex-071-01-tangled.html` |
| ex-071-02 | A logic layer with no DOM | browser page | `examples/ex-071-02-logic-module.js`, `examples/ex-071-02-logic-module.html` |
| ex-071-03 | Event handlers as a thin controller | browser page | `examples/ex-071-03-controller.js`, `examples/ex-071-03-controller.html` |
| ex-071-04 | Changing the view without touching rules | browser page | `examples/ex-071-04-view-swap.js`, `examples/ex-071-04-view-swap.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-071-a** (type A): Pull the rule out of the handler · `exercises/exercise-071-a-extract-rule/`
- **exercise-071-b** (type B): Three layers for a grade report · `exercises/exercise-071-b-grade-report/`
- **exercise-071-c** (type C): A layered unit converter · `exercises/exercise-071-c-layered-converter/`

## Debugging investigation

`debugging/debug-071-rule-reads-dom/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
