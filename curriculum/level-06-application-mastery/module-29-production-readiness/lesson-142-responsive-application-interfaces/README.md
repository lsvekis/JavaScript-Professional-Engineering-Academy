# Lesson 142: Responsive application interfaces

Level 6 (Application Development Mastery) · Module 29: Production Readiness · about 50 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-142-responsive-application-interfaces/

## Objective

Build responsive interfaces: mobile-first layouts with fluid grids, breakpoints and container queries, fluid typography, responsive images with srcset, touch-friendly targets and JavaScript that reacts to size changes efficiently.

## Prerequisites

- Lesson 141: Accessibility engineering
- Lesson 75: Building maintainable browser applications

## Summary

- Design mobile first with fluid grids and units.
- Use breakpoints for pages and container queries for components.
- Serve fitting images with srcset and sizes.
- Keep targets large and react to size with CSS or ResizeObserver.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-142-01 | How auto-fit grids decide columns | console | `examples/ex-142-01-grid-columns.js` |
| ex-142-02 | Fluid typography with clamp() | console | `examples/ex-142-02-clamp.js` |
| ex-142-03 | Which image does srcset choose? | console | `examples/ex-142-03-srcset.js` |
| ex-142-04 | Reacting to a container's size | browser page | `examples/ex-142-04-observer.js`, `examples/ex-142-04-observer.html` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-142-a** (type A): Desktop-first breakpoints · `exercises/exercise-142-a-desktop-first/`
- **exercise-142-b** (type B): Choose the image · `exercises/exercise-142-b-pick-image/`
- **exercise-142-c** (type C): A responsive layout report · `exercises/exercise-142-c-layout-report/`

## Debugging investigation

`debugging/debug-142-breakpoint-gap/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
