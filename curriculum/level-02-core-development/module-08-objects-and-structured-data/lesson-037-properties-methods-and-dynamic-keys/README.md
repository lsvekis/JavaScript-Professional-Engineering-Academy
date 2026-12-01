# Lesson 37: Properties, methods and dynamic keys

Level 2 (Core JavaScript Development) · Module 8: Objects and Structured Data · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-037-properties-methods-and-dynamic-keys/

## Objective

Use bracket notation and computed keys for dynamic property names, iterate with Object.keys, values and entries, and add methods that use this.

## Prerequisites

- Lesson 36: Creating JavaScript objects

## Summary

- obj[key] reads a property whose name is in a variable.
- { [key]: value } builds a computed key.
- Object.keys, values and entries turn objects into arrays.
- Methods use this to reach their object; avoid arrow functions as methods.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-037-01 | Reading a key from a variable | console | `examples/ex-037-01-bracket.js` |
| ex-037-02 | Computed keys | console | `examples/ex-037-02-computed-key.js` |
| ex-037-03 | Looping over an object | console | `examples/ex-037-03-entries-loop.js` |
| ex-037-04 | Methods and this | console | `examples/ex-037-04-methods-this.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-037-a** (type A): Dot or brackets? · `exercises/exercise-037-a-dot-to-bracket/`
- **exercise-037-b** (type B): Settings summary · `exercises/exercise-037-b-settings-summary/`
- **exercise-037-c** (type C): Counter with methods · `exercises/exercise-037-c-counter-object/`

## Debugging investigation

`debugging/debug-037-method-loses-this/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
