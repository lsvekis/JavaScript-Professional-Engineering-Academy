# Lesson 84: POST requests and data submission

Level 4 (Advanced JavaScript) · Module 17: APIs and Network Communication · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-084-post-requests-and-data-submission/

## Objective

Send data with POST, PATCH and DELETE: serialise JSON bodies, set Content-Type, read 201 responses and Location headers, and show validation errors from 422 responses.

## Prerequisites

- Lesson 83: Query parameters and request headers
- Lesson 61: Reading form values

## Summary

- POST creates, PATCH changes, DELETE removes.
- Send JSON as a string with Content-Type: application/json.
- 201 means created; read Location and the returned item.
- Show 422 validation messages next to the fields.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-084-01 | Creating an order | console | `examples/ex-084-01-post-json.js` |
| ex-084-02 | Showing validation errors | console | `examples/ex-084-02-validation.js` |
| ex-084-03 | Updating and deleting | console | `examples/ex-084-03-patch-delete.js` |
| ex-084-04 | Sending a form | console | `examples/ex-084-04-form-data.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-084-a** (type A): The server says the body is not JSON · `exercises/exercise-084-a-object-body/`
- **exercise-084-b** (type B): Toggle a todo · `exercises/exercise-084-b-toggle-todo/`
- **exercise-084-c** (type C): A checkout client · `exercises/exercise-084-c-checkout-client/`

## Debugging investigation

`debugging/debug-084-double-stringify/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
