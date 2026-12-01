# Lesson 74: Filtering, searching and pagination

Level 3 (Interactive Web Applications) · Module 15: Interactive Application Architecture · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-074-filtering-searching-and-pagination/

## Objective

Implement search, filters, sorting and pagination as pure functions over state, and render the visible page with counts and accessible controls.

## Prerequisites

- Lesson 73: State-driven rendering
- Lesson 33: filter and selection

## Summary

- Search, filter, sort and paginate with small pure functions.
- Run them in order: search → filter → sort → page.
- Reset to page 1 when the query changes and clamp the page.
- Show counts and empty states, and mark the current page accessibly.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-074-01 | The search → filter → sort → page pipeline | browser page | `examples/ex-074-01-pipeline.js`, `examples/ex-074-01-pipeline.html` |
| ex-074-02 | Rendering live search results | browser page | `examples/ex-074-02-live-search.js`, `examples/ex-074-02-live-search.html` |
| ex-074-03 | A pager component | browser page | `examples/ex-074-03-pager.js`, `examples/ex-074-03-pager.html` |
| ex-074-04 | Reset to page 1 when filters change | browser page | `examples/ex-074-04-reset-page.js`, `examples/ex-074-04-reset-page.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-074-a** (type A): Page 1 skips the first items · `exercises/exercise-074-a-off-by-one-page/`
- **exercise-074-b** (type B): Filter and sort books · `exercises/exercise-074-b-filter-sort/`
- **exercise-074-c** (type C): A searchable, paged list · `exercises/exercise-074-c-paged-table/`

## Debugging investigation

`debugging/debug-074-empty-page-after-search/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
