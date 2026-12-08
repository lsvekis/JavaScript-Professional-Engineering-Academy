# Lesson 109: Environment variables and configuration

Level 5 (Professional JavaScript Engineering) · Module 22: Node.js Development · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-109-environment-variables-and-configuration/

## Objective

Configure applications with environment variables and .env files, validate configuration at startup, keep secrets out of code and use exit codes correctly.

## Prerequisites

- Lesson 108: Working with files and directories

## Summary

- Configuration comes from the environment, not the code.
- Env values are strings: convert and validate once.
- Keep secrets in .env (ignored) and document them in .env.example.
- Fail fast and use exit codes.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-109-01 | Parsing a .env file | console | `examples/ex-109-01-parse-env-file.js` |
| ex-109-02 | Typed configuration with defaults | console | `examples/ex-109-02-typed-config.js` |
| ex-109-03 | Validate at startup | console | `examples/ex-109-03-fail-fast.js` |
| ex-109-04 | Logging configuration safely | console | `examples/ex-109-04-mask-secrets.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-109-a** (type A): "false" is truthy · `exercises/exercise-109-a-string-false/`
- **exercise-109-b** (type B): Check against .env.example · `exercises/exercise-109-b-env-example/`
- **exercise-109-c** (type C): A configuration loader · `exercises/exercise-109-c-config-loader/`

## Debugging investigation

`debugging/debug-109-port-string/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
