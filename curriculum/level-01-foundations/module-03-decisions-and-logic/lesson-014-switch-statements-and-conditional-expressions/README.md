# Lesson 14: Switch statements and conditional expressions

Level 1 (JavaScript Foundations) · Module 3: Decisions and Logic · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-014-switch-statements-and-conditional-expressions/

## Objective

Use switch for one value compared against many cases, remember break, and use the conditional (ternary) operator for short two-way choices.

## Prerequisites

- Lesson 13: If, else if and else

## Summary

- switch compares one value with several cases using ===.
- End each case with break unless fall-through is intended and commented.
- default handles unmatched values.
- Use condition ? a : b for short two-way choices; avoid nesting it.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-014-01 | switch with break | console | `examples/ex-014-01-switch-basic.js` |
| ex-014-02 | Missing break: fall-through | console | `examples/ex-014-02-fall-through.js` |
| ex-014-03 | Grouping cases on purpose | console | `examples/ex-014-03-grouped-cases.js` |
| ex-014-04 | The conditional operator | console | `examples/ex-014-04-ternary.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-014-a** (type A): Add the missing breaks · `exercises/exercise-014-a-add-the-breaks/`
- **exercise-014-b** (type B): Order status messages · `exercises/exercise-014-b-status-messages/`
- **exercise-014-c** (type C): Cart badge text · `exercises/exercise-014-c-cart-badge/`

## Debugging investigation

`debugging/debug-014-two-discounts-applied/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
