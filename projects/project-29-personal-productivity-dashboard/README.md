# Project 29: Personal Productivity Dashboard

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-29-personal-productivity-dashboard/

A dashboard made of reusable widget components: today's tasks, a water counter, a quote of the day and focus hours. Widgets can be shown, hidden and reordered, and everything is saved.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Widget components | Build a reusable card() component and four widgets from it. | browser page |
| 2 | Settings and interaction | Show, hide and reorder widgets, and make the widgets interactive. | browser page |
| 3 | Persistence you can trust | Save the dashboard and load only valid data. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-29-personal-productivity-dashboard/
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

- **A widget's buttons stop working after a change.** Every render builds new elements. Keep the listeners on #widgets and #settings, not on the buttons.
- **Two widgets have the same heading id.** Give each card a unique id, for example with a counter.
- **Old saved data breaks the page.** Merge saved settings with the defaults and check the order before using it.

## Extension challenges

1. Add a notes widget built with card().
2. Let the user collapse a widget.
3. Add a Reset dashboard button.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
