# Lesson 90: Iterators, generators and iterable objects

Level 4 (Advanced JavaScript) · Module 18: Advanced Objects and Language Features · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-090-iterators-generators-and-iterable-objects/

## Objective

Use the iteration protocol, make custom objects iterable with Symbol.iterator, and write generator functions for lazy and infinite sequences.

## Prerequisites

- Lesson 87: Classes and constructors
- Lesson 49: Hoisting and the temporal dead zone

## Summary

- Iterators return { value, done } from next().
- Symbol.iterator makes any object work with for...of and spread.
- Generators pause at each yield and make iterators easy.
- Lazy pipelines process only what is needed.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-090-01 | The protocol by hand | console | `examples/ex-090-01-manual-iterator.js` |
| ex-090-02 | An iterable class with a generator | console | `examples/ex-090-02-generator-class.js` |
| ex-090-03 | Infinite sequences, taken lazily | console | `examples/ex-090-03-infinite.js` |
| ex-090-04 | Walking a tree with yield* | console | `examples/ex-090-04-yield-star.js` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-090-a** (type A): The scores cannot be looped · `exercises/exercise-090-a-plain-object-not-iterable/`
- **exercise-090-b** (type B): A range generator · `exercises/exercise-090-b-range-generator/`
- **exercise-090-c** (type C): A lazy data pipeline · `exercises/exercise-090-c-lazy-pipeline/`

## Debugging investigation

`debugging/debug-090-reused-iterator/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
