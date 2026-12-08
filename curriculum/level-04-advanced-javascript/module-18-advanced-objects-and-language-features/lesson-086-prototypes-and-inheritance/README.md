# Lesson 86: Prototypes and inheritance

Level 4 (Advanced JavaScript) · Module 18: Advanced Objects and Language Features · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-086-prototypes-and-inheritance/

## Objective

Explain prototypes and the prototype chain, create objects with Object.create, and tell own properties from inherited ones.

## Prerequisites

- Lesson 40: Modeling real-world information
- Lesson 45: Sets, Maps and modern collection patterns

## Summary

- Objects inherit through a chain of prototypes.
- Lookups walk the chain; writes create own properties.
- Object.hasOwn tells own from inherited.
- Shared prototypes should hold methods, not per-object data.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-086-01 | Walking the chain | console | `examples/ex-086-01-lookup.js` |
| ex-086-02 | Own or inherited? | console | `examples/ex-086-02-own-vs-inherited.js` |
| ex-086-03 | Writing creates an own property | console | `examples/ex-086-03-write-shadows.js` |
| ex-086-04 | Built-in prototypes | console | `examples/ex-086-04-built-ins.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-086-a** (type A): Every player shares one inventory · `exercises/exercise-086-a-shared-array/`
- **exercise-086-b** (type B): Own and inherited keys · `exercises/exercise-086-b-own-keys/`
- **exercise-086-c** (type C): Layered settings · `exercises/exercise-086-c-defaults-chain/`

## Debugging investigation

`debugging/debug-086-for-in-copies-inherited/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
