# Lesson 129: Modeling application data

Level 6 (Application Development Mastery) · Module 26: Professional Application Design · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-129-modeling-application-data/

## Objective

Model data: identify entities, attributes and relationships, choose keys, normalise to avoid duplication, validate with schemas and plan for change with versions and migrations.

## Prerequisites

- Lesson 128: Designing application architecture
- Lesson 114: Database integration fundamentals

## Summary

- Identify entities, attributes and relationships.
- Reference by id; store each fact once.
- Use precise types: cents, ISO dates, enums.
- Version data and change it with migrations.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-129-01 | The cost of duplicated data | console | `examples/ex-129-01-duplication.js` |
| ex-129-02 | One-to-many and many-to-many | console | `examples/ex-129-02-relationships.js` |
| ex-129-03 | A schema for an entity | console | `examples/ex-129-03-schema.js` |
| ex-129-04 | Versioned data and migrations | console | `examples/ex-129-04-migrations.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-129-a** (type A): Reference by id · `exercises/exercise-129-a-use-ids/`
- **exercise-129-b** (type B): Money in cents · `exercises/exercise-129-b-money-cents/`
- **exercise-129-c** (type C): Normalise a flat export · `exercises/exercise-129-c-normalise-orders/`

## Debugging investigation

`debugging/debug-129-string-ids/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
