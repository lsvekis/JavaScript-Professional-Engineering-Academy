# Project 39: Modular Component Library

Level 4 (Advanced JavaScript) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-39-modular-component-library/

A small, accessible component library: an event emitter, a tabs model and a disclosure group written as classes with private fields, and DOM adapters that mount a switch, tabs and an accordion from HTML attributes.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | An event emitter | Write the Emitter class and use it for a switch and the event log. | browser page |
| 2 | Tabs | Model tabs with a class and connect it to accessible markup. | browser page |
| 3 | Accordion | Add a disclosure group with single and multiple modes. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-39-modular-component-library/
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

- **this.#index is undefined in a subclass.** Call super() first in the constructor.
- **Arrow keys do nothing.** Listen on the tablist and make sure a tab has focus (tabIndex 0 on the selected tab).
- **A handler runs twice.** Each mount adds handlers; mount every element once.

## Extension challenges

1. Add a Dialog component with focus trapping and Escape to close.
2. Let a tab list be vertical (ArrowUp/ArrowDown).
3. Publish the library as ES modules with import/export.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
