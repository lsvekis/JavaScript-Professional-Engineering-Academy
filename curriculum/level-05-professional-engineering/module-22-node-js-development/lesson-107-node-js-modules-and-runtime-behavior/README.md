# Lesson 107: Node.js modules and runtime behavior

Level 5 (Professional JavaScript Engineering) · Module 22: Node.js Development · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-107-node-js-modules-and-runtime-behavior/

## Objective

Use CommonJS and ES modules in Node, import built-in modules with the node: prefix, understand module caching and scope, and use Buffers and events.

## Prerequisites

- Lesson 106: Understanding Node.js
- Lesson 91: ES module imports and exports

## Summary

- Node has CommonJS (require) and ES modules (import).
- Use node: for built-ins.
- Modules run once and are cached; exports are shared.
- EventEmitter and Buffer are core Node building blocks.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-107-01 | CommonJS or ES module? | console | `examples/ex-107-01-module-type.js` |
| ex-107-02 | Private by default | console | `examples/ex-107-02-module-scope.js` |
| ex-107-03 | A small EventEmitter | console | `examples/ex-107-03-event-emitter.js` |
| ex-107-04 | Bytes versus characters | console | `examples/ex-107-04-buffers.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-107-a** (type A): Shared module state · `exercises/exercise-107-a-shared-state/`
- **exercise-107-b** (type B): Resolve an import · `exercises/exercise-107-b-resolve-specifier/`
- **exercise-107-c** (type C): Build a module loader · `exercises/exercise-107-c-mini-require/`

## Debugging investigation

`debugging/debug-107-emitter-leak/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
