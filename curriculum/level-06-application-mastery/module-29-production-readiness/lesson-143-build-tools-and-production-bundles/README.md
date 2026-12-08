# Lesson 143: Build tools and production bundles

Level 6 (Application Development Mastery) · Module 29: Production Readiness · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-143-build-tools-and-production-bundles/

## Objective

Understand build tools and production bundles: resolve a module graph, bundle and split code, remove unused exports, minify, add content hashes for caching, replace environment values and keep source maps.

## Prerequisites

- Lesson 142: Responsive application interfaces
- Lesson 94: Design patterns and reusable services
- Lesson 105: npm, package.json and project dependencies

## Summary

- Bundlers follow imports from entry points.
- Tree shake, minify and split code for smaller loads.
- Hash file names for safe long-term caching.
- Keep source maps and enforce bundle budgets.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-143-01 | Tree shaking unused exports | console | `examples/ex-143-01-tree-shake.js` |
| ex-143-02 | A tiny minifier | console | `examples/ex-143-02-minify.js` |
| ex-143-03 | Content hashes for caching | console | `examples/ex-143-03-hash.js` |
| ex-143-04 | Code splitting with dynamic import | console | `examples/ex-143-04-split.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-143-a** (type A): Development code in production · `exercises/exercise-143-a-dev-only/`
- **exercise-143-b** (type B): Resolve a module graph · `exercises/exercise-143-b-graph/`
- **exercise-143-c** (type C): A bundle budget check · `exercises/exercise-143-c-bundle-budget/`

## Debugging investigation

`debugging/debug-143-stale-cache/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
