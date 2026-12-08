# Lesson 81: HTTP fundamentals

Level 4 (Advanced JavaScript) · Module 17: APIs and Network Communication · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-081-http-fundamentals/

## Objective

Describe HTTP requests and responses: URLs, methods, headers, bodies and status codes, and read them from a fetch Response.

## Prerequisites

- Lesson 79: Async and await
- Lesson 69: JSON serialization

## Summary

- HTTP requests have a method, URL, headers and an optional body.
- Responses have a status code, headers and a body.
- res.ok is true for every 2xx status.
- Use the URL API to read and build addresses.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-081-01 | The parts of a URL | console | `examples/ex-081-01-url-parts.js` |
| ex-081-02 | Reading a response | console | `examples/ex-081-02-response.js` |
| ex-081-03 | Status code families | console | `examples/ex-081-03-status-classes.js` |
| ex-081-04 | Methods on one resource | console | `examples/ex-081-04-methods.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-081-a** (type A): A new todo is reported as an error · `exercises/exercise-081-a-created-is-success/`
- **exercise-081-b** (type B): Describe a request · `exercises/exercise-081-b-describe-url/`
- **exercise-081-c** (type C): An API health report · `exercises/exercise-081-c-status-report/`

## Debugging investigation

`debugging/debug-081-status-string-compare/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
