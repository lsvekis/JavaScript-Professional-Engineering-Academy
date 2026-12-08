# Lesson 140: Integrating AI into JavaScript applications

Level 6 (Application Development Mastery) · Module 28: AI-Assisted JavaScript Development · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-140-integrating-ai-into-javascript-applications/

## Objective

Integrate AI into a JavaScript application: call a model API from a server-side layer, keep keys secret, validate and constrain outputs, handle errors, rate limits and timeouts, and design a fallback when the AI is unavailable.

## Prerequisites

- Lesson 139: Debugging and refactoring with AI
- Lesson 112: REST API design
- Lesson 123: Secrets, permissions and dependency security

## Summary

- Call models from your server; keep keys secret.
- Validate structured output; treat replies as untrusted.
- Handle timeouts, 401s and 429s; cache and track usage.
- Separate instructions from user content and design fallbacks.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-140-01 | A server-side proxy keeps the key secret | console | `examples/ex-140-01-proxy.js` |
| ex-140-02 | Validate the model's answer | console | `examples/ex-140-02-validate-output.js` |
| ex-140-03 | Handling rate limits | console | `examples/ex-140-03-rate-limit.js` |
| ex-140-04 | Prompt injection in user content | console | `examples/ex-140-04-injection.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-140-a** (type A): The key in the browser · `exercises/exercise-140-a-key-in-browser/`
- **exercise-140-b** (type B): Parse structured output safely · `exercises/exercise-140-b-parse-extract/`
- **exercise-140-c** (type C): A robust AI client · `exercises/exercise-140-c-ai-client/`

## Debugging investigation

`debugging/debug-140-missing-bearer/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
