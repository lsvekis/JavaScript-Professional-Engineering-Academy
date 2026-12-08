# Lesson 121: Input validation and output encoding

Level 5 (Professional JavaScript Engineering) · Module 25: Security and Performance · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-121-input-validation-and-output-encoding/

## Objective

Validate input on the server with allow-lists and schemas, normalise before checking, and encode output for its context (HTML, attributes, URLs, JSON) so data is never treated as code.

## Prerequisites

- Lesson 115: Authentication and authorization concepts
- Lesson 120: Regression testing and continuous integration

## Summary

- Treat all input as untrusted and validate it on the server.
- Use allow-lists and schemas; reject unknown fields.
- Normalise before checking.
- Encode output for its exact context.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-121-01 | Allow-lists beat block-lists | console | `examples/ex-121-01-allow-list.js` |
| ex-121-02 | Validating with a schema | console | `examples/ex-121-02-schema.js` |
| ex-121-03 | Encoding depends on context | console | `examples/ex-121-03-contexts.js` |
| ex-121-04 | Normalise before you compare | console | `examples/ex-121-04-normalise.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-121-a** (type A): The server must check too · `exercises/exercise-121-a-server-check/`
- **exercise-121-b** (type B): Escape for HTML · `exercises/exercise-121-b-escape-html/`
- **exercise-121-c** (type C): A safe profile update · `exercises/exercise-121-c-profile-update/`

## Debugging investigation

`debugging/debug-121-escape-order/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
