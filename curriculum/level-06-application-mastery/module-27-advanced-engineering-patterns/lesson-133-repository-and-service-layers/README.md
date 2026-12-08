# Lesson 133: Repository and service layers

Level 6 (Application Development Mastery) · Module 27: Advanced Engineering Patterns · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-133-repository-and-service-layers/

## Objective

Separate an application into a repository layer (data access behind a small interface) and a service layer (business rules and workflows), keep handlers thin, and test each layer alone.

## Prerequisites

- Lesson 132: Strategy and factory patterns
- Lesson 114: Database integration fundamentals

## Summary

- Repositories hide storage behind purposeful methods.
- Services hold business rules and workflows.
- Handlers stay thin and map errors to responses.
- Test services with fake repositories; test repositories against storage.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-133-01 | An in-memory repository | console | `examples/ex-133-01-memory-repo.js` |
| ex-133-02 | The same interface over SQL | console | `examples/ex-133-02-sql-repo.js` |
| ex-133-03 | A service with business rules | console | `examples/ex-133-03-service.js` |
| ex-133-04 | A thin handler | console | `examples/ex-133-04-thin-handler.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-133-a** (type A): The leaking repository · `exercises/exercise-133-a-leaky-repo/`
- **exercise-133-b** (type B): A to-do repository · `exercises/exercise-133-b-todo-repo/`
- **exercise-133-c** (type C): A points-transfer service · `exercises/exercise-133-c-transfer-service/`

## Debugging investigation

`debugging/debug-133-half-saved/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
