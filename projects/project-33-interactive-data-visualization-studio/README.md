# Project 33: Interactive Data Visualization Studio

Level 4 (Advanced JavaScript) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-33-interactive-data-visualization-studio/

Type or paste label,value rows and get a bar or line chart drawn as accessible SVG, with a nice axis, error messages per line and a summary.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Parse the data | Turn text into rows, report bad lines and pick a nice axis maximum. | browser page |
| 2 | Draw the bar chart | Compute bar positions and draw them as accessible SVG. | browser page |
| 3 | Line chart and summary | Add a second chart type and a summary. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-33-interactive-data-visualization-studio/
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
```

## Troubleshooting

- **Nothing appears in the SVG.** SVG elements need document.createElementNS with the SVG namespace, not createElement.
- **Bars hang from the top.** SVG y grows downwards: y = height − h.
- **The axis says max 0.30000000000000004.** Round with the r1 helper or pick from the 1, 2, 5 steps.

## Extension challenges

1. Add horizontal grid lines at quarters of the axis maximum.
2. Support negative values with a zero line.
3. Download the chart as an .svg file with a Blob.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
