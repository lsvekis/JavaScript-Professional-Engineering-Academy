# Lesson 96: Canvas and graphical applications

Level 4 (Advanced JavaScript) · Module 20: Advanced Browser Capabilities · about 55 minutes

Online: https://discoveryvip.com/javascript-professional-academy/lessons/lesson-096-canvas-and-graphical-applications/

## Objective

Draw with the Canvas 2D API: coordinates, shapes, paths, text and pixels; animate with requestAnimationFrame; and map mouse positions to canvas coordinates.

## Prerequisites

- Lesson 55: Updating styles, attributes and classes
- Lesson 80: The event loop and task queues

## Summary

- Canvas is a pixel surface drawn with a 2D context.
- y grows downwards from the top-left corner.
- Use paths for shapes and redraw everything each frame.
- Animate with requestAnimationFrame and elapsed time.

## Examples

| Id | Title | Runs in | File |
| --- | --- | --- | --- |
| ex-096-01 | Shapes, paths and text | browser page | `examples/ex-096-01-shapes.js`, `examples/ex-096-01-shapes.html`, `examples/ex-096-01-shapes.css` |
| ex-096-02 | A bar chart from data | browser page | `examples/ex-096-02-bar-chart.js`, `examples/ex-096-02-bar-chart.html`, `examples/ex-096-02-bar-chart.css` |
| ex-096-03 | Animation with requestAnimationFrame | browser page | `examples/ex-096-03-animate.js`, `examples/ex-096-03-animate.html`, `examples/ex-096-03-animate.css` |
| ex-096-04 | Clicks in canvas coordinates | browser page | `examples/ex-096-04-hit-test.js`, `examples/ex-096-04-hit-test.html`, `examples/ex-096-04-hit-test.css` |

Run a console example with Node.js: `node examples/<file>.js`. Open browser examples (with an `.html` file) in a browser.

## Exercises

- **exercise-096-a** (type A): Every circle turns red · `exercises/exercise-096-a-missing-begin-path/`
- **exercise-096-b** (type B): Draw a grid · `exercises/exercise-096-b-grid/`
- **exercise-096-c** (type C): A line chart with points · `exercises/exercise-096-c-line-chart/`

## Debugging investigation

`debugging/debug-096-canvas-trails/`

## Files

- `lesson.json`: all lesson text, quiz, prediction, prompts and example metadata (the website is built from it)
- `examples/`: runnable example source files
- `exercises/`: starter, solution and tests for each exercise
