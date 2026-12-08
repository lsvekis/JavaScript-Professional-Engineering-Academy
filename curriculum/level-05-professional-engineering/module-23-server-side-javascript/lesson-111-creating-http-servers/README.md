# Lesson 111: Creating HTTP servers

Level 5 (Professional JavaScript Engineering) · Module 23: Server-Side JavaScript · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-111-creating-http-servers/

## Objective

Create HTTP servers in Node: read the method, URL, headers and body of a request, and send responses with status codes, headers and JSON.

## Prerequisites

- Lesson 110: Building command-line applications
- Lesson 81: HTTP fundamentals

## Summary

- createServer(handler) answers every request with req and res.
- Set the status and headers, then call end exactly once.
- Parse URLs and bodies safely; answer 4xx for bad input.
- Never leak internal errors.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-111-01 | Sending JSON | console | `examples/ex-111-01-json-response.js` |
| ex-111-02 | Different answers for different URLs | console | `examples/ex-111-02-routing-by-url.js` |
| ex-111-03 | Reading a JSON body | console | `examples/ex-111-03-read-body.js` |
| ex-111-04 | Serving files with the right type | console | `examples/ex-111-04-static-files.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-111-a** (type A): The right status code · `exercises/exercise-111-a-status-404/`
- **exercise-111-b** (type B): A sendJson helper · `exercises/exercise-111-b-send-json/`
- **exercise-111-c** (type C): A notes server · `exercises/exercise-111-c-notes-server/`

## Debugging investigation

`debugging/debug-111-missing-return/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
