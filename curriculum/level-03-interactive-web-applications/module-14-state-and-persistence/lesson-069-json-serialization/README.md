# Lesson 69: JSON serialization

Level 3 (Interactive Web Applications) · Module 14: State and Persistence · about 40 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-069-json-serialization/

## Objective

Convert data to and from JSON with JSON.stringify and JSON.parse, handle invalid JSON, and know which values JSON cannot represent.

## Prerequisites

- Lesson 68: Local storage and session storage
- Lesson 36: Creating JavaScript objects

## Summary

- JSON is text that represents objects, arrays and simple values.
- stringify to save or send; parse to load or receive.
- Some values (undefined, functions, Date, Map, Set, NaN) do not survive unchanged.
- Parse inside try/catch and validate the shape.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-069-01 | Saving an array of objects | browser page | `examples/ex-069-01-round-trip.js`, `examples/ex-069-01-round-trip.html` |
| ex-069-02 | What JSON loses | browser page | `examples/ex-069-02-lossy.js`, `examples/ex-069-02-lossy.html` |
| ex-069-03 | Parsing safely | browser page | `examples/ex-069-03-safe-parse.js`, `examples/ex-069-03-safe-parse.html` |
| ex-069-04 | Pretty printing and revivers | browser page | `examples/ex-069-04-reviver.js`, `examples/ex-069-04-reviver.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-069-a** (type A): "[object Object]" in storage · `exercises/exercise-069-a-object-object/`
- **exercise-069-b** (type B): Persist a to-do list · `exercises/exercise-069-b-persist-todos/`
- **exercise-069-c** (type C): Load with validation · `exercises/exercise-069-c-versioned-load/`

## Debugging investigation

`debugging/debug-069-crash-on-old-data/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
