# Lesson 141: Accessibility engineering

Level 6 (Application Development Mastery) · Module 29: Production Readiness · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-141-accessibility-engineering/

## Objective

Engineer accessibility: use semantic HTML first, give every control a name, manage focus and keyboard interaction, announce changes with live regions, meet contrast requirements and automate accessibility checks.

## Prerequisites

- Lesson 140: Integrating AI into JavaScript applications
- Lesson 74: Filtering, searching and pagination

## Summary

- Use semantic HTML first.
- Give every control an accessible name.
- Manage focus and announce changes with live regions.
- Meet contrast ratios and automate checks in CI.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-141-01 | A small accessibility audit | browser page | `examples/ex-141-01-audit.js`, `examples/ex-141-01-audit.html` |
| ex-141-02 | Computing contrast ratios | console | `examples/ex-141-02-contrast.js` |
| ex-141-03 | Announcing changes with a live region | browser page | `examples/ex-141-03-live-region.js`, `examples/ex-141-03-live-region.html` |
| ex-141-04 | A keyboard-friendly disclosure | browser page | `examples/ex-141-04-disclosure.js`, `examples/ex-141-04-disclosure.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-141-a** (type A): The div that pretends to be a button · `exercises/exercise-141-a-div-button/`
- **exercise-141-b** (type B): Check a palette · `exercises/exercise-141-b-contrast-check/`
- **exercise-141-c** (type C): An accessibility linter · `exercises/exercise-141-c-a11y-linter/`

## Debugging investigation

`debugging/debug-141-focus-lost/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
