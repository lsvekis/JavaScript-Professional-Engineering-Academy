# Lesson 83: Query parameters and request headers

Level 4 (Advanced JavaScript) · Module 17: APIs and Network Communication · about 45 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-083-query-parameters-and-request-headers/

## Objective

Build query strings safely with URLSearchParams, send request headers such as Accept and Authorization, and read response headers such as totals for pagination.

## Prerequisites

- Lesson 82: Fetch and JSON

## Summary

- Query parameters filter, sort and page data.
- Build them with URL and URLSearchParams so input is encoded.
- Send headers in fetch options; read response headers with get.
- Credentials go in headers, never in URLs.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-083-01 | Encoding user input | console | `examples/ex-083-01-encode.js` |
| ex-083-02 | Filters from an object | console | `examples/ex-083-02-filters.js` |
| ex-083-03 | Sending and reading headers | console | `examples/ex-083-03-headers.js` |
| ex-083-04 | Paging with a total header | console | `examples/ex-083-04-pagination.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-083-a** (type A): The weather search drops the units · `exercises/exercise-083-a-unencoded-city/`
- **exercise-083-b** (type B): Load the profile with a token · `exercises/exercise-083-b-authorized-request/`
- **exercise-083-c** (type C): A search client with pages · `exercises/exercise-083-c-search-client/`

## Debugging investigation

`debugging/debug-083-bearer-missing/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
