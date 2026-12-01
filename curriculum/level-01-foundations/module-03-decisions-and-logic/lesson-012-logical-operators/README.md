# Lesson 12: Logical operators

Level 1 (JavaScript Foundations) · Module 3: Decisions and Logic · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-012-logical-operators/

## Objective

Combine conditions with &&, || and !, predict short-circuit evaluation, and use logical operators to choose values.

## Prerequisites

- Lesson 11: Comparison operators

## Summary

- && needs both, || needs one, ! flips.
- && binds tighter than ||; use parentheses for mixed rules.
- Evaluation short-circuits once the result is known.
- || and && return an operand, which makes || useful for defaults (?? when 0 is valid).

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-012-01 | A truth table | console | `examples/ex-012-01-truth-table.js` |
| ex-012-02 | Combining real rules | console | `examples/ex-012-02-shipping-rule.js` |
| ex-012-03 | Short-circuit evaluation | console | `examples/ex-012-03-short-circuit.js` |
| ex-012-04 | && and || return a value | console | `examples/ex-012-04-operands-returned.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-012-a** (type A): Fix the discount rule · `exercises/exercise-012-a-fix-the-discount-rule/`
- **exercise-012-b** (type B): Can the shopper check out? · `exercises/exercise-012-b-can-checkout/`
- **exercise-012-c** (type C): Library access rules · `exercises/exercise-012-c-access-rules/`

## Debugging investigation

`debugging/debug-012-free-shipping-for-everyone/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
