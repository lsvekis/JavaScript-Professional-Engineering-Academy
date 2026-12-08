# Lesson 92: Organizing multi-file applications

Level 4 (Advanced JavaScript) · Module 19: Modules and Application Architecture · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-092-organizing-multi-file-applications/

## Objective

Organize a multi-file application into layers (data, logic, state, UI, services), give each module one responsibility, and keep dependencies pointing one way.

## Prerequisites

- Lesson 91: ES module imports and exports
- Lesson 75: Building maintainable browser applications

## Summary

- Give each module one responsibility.
- Organize by layers or features with a small entry point.
- Keep dependencies pointing from UI toward logic.
- Avoid circular imports by extracting shared code.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-092-01 | One feature in layers | console | `examples/ex-092-01-layers.js` |
| ex-092-02 | Checking dependency direction | console | `examples/ex-092-02-dependency-direction.js` |
| ex-092-03 | Finding a circular dependency | console | `examples/ex-092-03-find-cycle.js` |
| ex-092-04 | Layers or feature folders | console | `examples/ex-092-04-feature-folders.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-092-a** (type A): The total function prints instead of returning · `exercises/exercise-092-a-logic-touches-ui/`
- **exercise-092-b** (type B): Which layer is it? · `exercises/exercise-092-b-classify-files/`
- **exercise-092-c** (type C): A module load order · `exercises/exercise-092-c-load-order/`

## Debugging investigation

`debugging/debug-092-logic-reads-dom/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
