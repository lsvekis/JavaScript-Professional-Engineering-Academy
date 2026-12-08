# Lesson 114: Database integration fundamentals

Level 5 (Professional JavaScript Engineering) · Module 23: Server-Side JavaScript · about 60 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-114-database-integration-fundamentals/

## Objective

Use a SQL database from JavaScript: create tables with constraints, insert and query with parameters, prevent SQL injection, map rows to objects and keep queries in a repository module.

## Prerequisites

- Lesson 113: Routing and middleware

## Summary

- Tables, rows and SQL statements store data durably.
- Constraints make the database enforce rules.
- Always use parameters: never build SQL from input.
- Keep data access in a repository.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-114-01 | Create, read, update, delete | console | `examples/ex-114-01-crud-sql.js` |
| ex-114-02 | Constraints catch bad data | console | `examples/ex-114-02-constraints.js` |
| ex-114-03 | SQL injection and parameters | console | `examples/ex-114-03-injection.js` |
| ex-114-04 | A repository module | console | `examples/ex-114-04-repository.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-114-a** (type A): Use parameters · `exercises/exercise-114-a-use-parameters/`
- **exercise-114-b** (type B): A contacts repository · `exercises/exercise-114-b-contacts-repo/`
- **exercise-114-c** (type C): A database-backed API · `exercises/exercise-114-c-db-api/`

## Debugging investigation

`debugging/debug-114-n-plus-one/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
