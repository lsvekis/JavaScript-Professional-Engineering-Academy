# Lesson 110: Building command-line applications

Level 5 (Professional JavaScript Engineering) · Module 22: Node.js Development · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-110-building-command-line-applications/

## Objective

Build command-line applications with subcommands, options, help text, input validation, readable output, standard streams and meaningful exit codes.

## Prerequisites

- Lesson 109: Environment variables and configuration

## Summary

- CLIs have subcommands, arguments and options.
- Provide --help and clear error messages.
- Results to stdout, errors to stderr, non-zero exit on failure.
- Keep logic in testable functions.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-110-01 | Helpful --help output | console | `examples/ex-110-01-help-text.js` |
| ex-110-02 | Dispatching subcommands | console | `examples/ex-110-02-dispatch.js` |
| ex-110-03 | Readable tables and JSON | console | `examples/ex-110-03-table-output.js` |
| ex-110-04 | A complete small CLI | console | `examples/ex-110-04-full-cli.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-110-a** (type A): Signal failure · `exercises/exercise-110-a-exit-code/`
- **exercise-110-b** (type B): Options with types and defaults · `exercises/exercise-110-b-options-parser/`
- **exercise-110-c** (type C): A task-list CLI · `exercises/exercise-110-c-todo-cli/`

## Debugging investigation

`debugging/debug-110-json-noise/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
