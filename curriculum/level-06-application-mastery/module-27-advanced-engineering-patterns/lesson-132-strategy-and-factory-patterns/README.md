# Lesson 132: Strategy and factory patterns

Level 6 (Application Development Mastery) · Module 27: Advanced Engineering Patterns · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-132-strategy-and-factory-patterns/

## Objective

Use the strategy pattern to swap algorithms behind one interface, and the factory pattern to create the right object from data; register new variants without editing existing code.

## Prerequisites

- Lesson 131: Observer and publish-subscribe patterns
- Lesson 88: Private fields and encapsulation

## Summary

- Strategies are interchangeable algorithms with one interface.
- Factories create the right object from data.
- Registries let you add variants without editing callers.
- Fail clearly for unknown names; do not over-apply patterns.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-132-01 | Strategies in a lookup object | console | `examples/ex-132-01-strategy-map.js` |
| ex-132-02 | Strategy objects with a shared interface | console | `examples/ex-132-02-strategy-objects.js` |
| ex-132-03 | A factory for notifications | console | `examples/ex-132-03-factory.js` |
| ex-132-04 | A registry that can be extended | console | `examples/ex-132-04-registry.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-132-a** (type A): The missing strategy · `exercises/exercise-132-a-missing-strategy/`
- **exercise-132-b** (type B): Shipping strategies · `exercises/exercise-132-b-shipping-strategies/`
- **exercise-132-c** (type C): A validator factory · `exercises/exercise-132-c-validator-factory/`

## Debugging investigation

`debugging/debug-132-shared-instance/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
