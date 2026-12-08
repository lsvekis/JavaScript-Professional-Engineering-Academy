# Lesson 115: Authentication and authorization concepts

Level 5 (Professional JavaScript Engineering) · Module 23: Server-Side JavaScript · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-115-authentication-and-authorization-concepts/

## Objective

Explain authentication and authorisation: hash passwords with a salt, compare securely, manage sessions or signed tokens, and enforce permissions with 401 and 403.

## Prerequisites

- Lesson 114: Database integration fundamentals

## Summary

- Authentication is who; authorisation is what.
- Store slow, salted password hashes; never plain text.
- Use secure session cookies or signed, expiring tokens.
- Check permissions on the server for every request: 401 vs 403.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-115-01 | Salted password hashes | console | `examples/ex-115-01-salted-hash.js` |
| ex-115-02 | Sessions with a random id | console | `examples/ex-115-02-sessions.js` |
| ex-115-03 | Signed tokens with HMAC | console | `examples/ex-115-03-signed-token.js` |
| ex-115-04 | 401, 403 and ownership checks | console | `examples/ex-115-04-authorise.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-115-a** (type A): Do not reveal which part was wrong · `exercises/exercise-115-a-same-message/`
- **exercise-115-b** (type B): Constant-time comparison · `exercises/exercise-115-b-safe-equal/`
- **exercise-115-c** (type C): Role-based permissions · `exercises/exercise-115-c-permissions/`

## Debugging investigation

`debugging/debug-115-role-from-client/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
