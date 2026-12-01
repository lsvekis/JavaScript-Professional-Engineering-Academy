# Project 24: Interactive Form Builder

Level 3 (Interactive Web Applications) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-24-interactive-form-builder/

Design a form from field definitions: add, reorder and remove fields, see a live accessible preview built with DOM methods, and export the definition as JSON.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Render from definitions | Draw the field list and build the preview with DOM methods. | browser page |
| 2 | Add, move and remove | Edit the definition with a form and delegated buttons. | browser page |
| 3 | Validate and export | Check the preview's required fields and save the design as JSON. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-24-interactive-form-builder/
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

- **Clicking a label does not focus its input.** Set label.htmlFor to the input's id.
- **Up and Down buttons stop working after a change.** They are rebuilt on every render; listen on #fields, not on each button.
- **Import accepts nonsense.** Check the parsed value is an array of complete field objects before using it.

## Extension challenges

1. Add a select field type with options.
2. Add placeholder text to fields.
3. Store the design in localStorage.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
