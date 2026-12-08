# Lesson 112: REST API design

Level 5 (Professional JavaScript Engineering) · Module 23: Server-Side JavaScript · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-112-rest-api-design/

## Objective

Design REST APIs: resources and URLs, methods, status codes, consistent JSON and error shapes, filtering, pagination and versioning.

## Prerequisites

- Lesson 111: Creating HTTP servers

## Summary

- Resources are nouns with URLs; methods are the verbs.
- Use precise status codes and one error shape.
- Filter, sort and paginate with query parameters and metadata.
- Version breaking changes.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-112-01 | Choosing status codes | console | `examples/ex-112-01-status-choice.js` |
| ex-112-02 | Filtering, sorting and pagination | console | `examples/ex-112-02-filter-paginate.js` |
| ex-112-03 | One error shape for every endpoint | console | `examples/ex-112-03-error-shape.js` |
| ex-112-04 | A complete resource | console | `examples/ex-112-04-crud-api.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-112-a** (type A): Created, not OK · `exercises/exercise-112-a-created-status/`
- **exercise-112-b** (type B): Validate a product body · `exercises/exercise-112-b-validate-product/`
- **exercise-112-c** (type C): A pagination helper · `exercises/exercise-112-c-paginate/`

## Debugging investigation

`debugging/debug-112-page-off-by-one/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
