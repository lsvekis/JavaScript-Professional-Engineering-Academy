# Project 2: Temperature Conversion Studio

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-02-temperature-conversion-studio/

Convert between Celsius, Fahrenheit and Kelvin, describe how a temperature feels and print a conversion table.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Core conversions | Write the four formulas between Celsius, Fahrenheit and Kelvin. | browser page |
| 2 | Convert and describe | Convert between any two units through Celsius and describe how a temperature feels. | browser page |
| 3 | Validate and table | Reject impossible input and print a conversion table with a loop. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-02-temperature-conversion-studio/
  README.md            this file
  requirements.md      problem, user stories, requirements, acceptance criteria
  architecture.md      layers, files and data flow
  prompts.md           AI development prompts
  project.json         canonical metadata (the website is built from it)
  starter/             where you begin
  checkpoints/         stage-NN-*/starter, complete, tests.json
  solution/            the finished application
  tests/               Node.js unit tests (node --test)
  sample-data/         fictional data used by the project
  screenshots/         captured from the solution by the browser tests
```

## Troubleshooting

- **The result shows NaN.** A function returned undefined, or a unit letter did not match. Run the logic tests to see which function fails.
- **The page freezes when I show the table.** The loop never ends when step is 0 or negative. Return "" before the loop when step is not greater than 0.
- **98.6 °F shows 36.99999.** Round the final result with roundTo(result, 2) inside convert.

## Extension challenges

1. Add the Rankine scale (°R = (°C + 273.15) × 9/5) to convert and unitSymbol, with tests.
2. Let the table use any unit pair, not only °C → °F.
3. Show a warning when a body temperature in °C is above 38.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
