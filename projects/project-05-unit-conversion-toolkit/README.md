# Project 5: Unit Conversion Toolkit

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-05-unit-conversion-toolkit/

Convert lengths and weights between metric and imperial units, refuse impossible conversions and read quantities typed as text such as '5 km'.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Unit factors | Give every unit its factor to a base unit. | browser page |
| 2 | Convert safely | Convert through the base unit and refuse impossible conversions. | browser page |
| 3 | Format and read text | Show tidy numbers and read quantities typed as text. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-05-unit-conversion-toolkit/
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

- **1 mi shows 1.6093440000000001.** Use formatNumber to round to four decimals for display.
- **'5 KM' is unknown.** Lower-case the unit with toLowerCase before checking it.
- **kg to km shows a number.** Compare the categories of both units before converting.

## Extension challenges

1. Add volume units (ml, l, cup, gal) through litres.
2. Add stones (14 lb) to the weight units.
3. Show the reverse conversion under the result.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
