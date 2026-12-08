# Lesson 113: Routing and middleware

Level 5 (Professional JavaScript Engineering) · Module 23: Server-Side JavaScript · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-113-routing-and-middleware/

## Objective

Build routing with URL parameters and a middleware pipeline: logging, body parsing, authentication and centralised error handling, in the right order.

## Prerequisites

- Lesson 112: REST API design

## Summary

- Routers map methods and paths (with params) to handlers.
- Middleware forms a pipeline; next() passes control on.
- Order matters: parse, authenticate, then handle.
- Wrap everything in one error handler.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-113-01 | Matching routes with parameters | console | `examples/ex-113-01-match-route.js` |
| ex-113-02 | The onion: before and after | console | `examples/ex-113-02-async-onion.js` |
| ex-113-03 | Middleware that stops the request | console | `examples/ex-113-03-auth-middleware.js` |
| ex-113-04 | A small framework on createServer | console | `examples/ex-113-04-mini-framework.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-113-a** (type A): Middleware order · `exercises/exercise-113-a-middleware-order/`
- **exercise-113-b** (type B): A route matcher · `exercises/exercise-113-b-route-matcher/`
- **exercise-113-c** (type C): Rate-limiting middleware · `exercises/exercise-113-c-rate-limit/`

## Debugging investigation

`debugging/debug-113-missing-next/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
