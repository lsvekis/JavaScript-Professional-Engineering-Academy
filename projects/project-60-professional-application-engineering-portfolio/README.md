# Project 60: Professional Application Engineering Portfolio

Level 6 (Application Development Mastery) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-60-professional-application-engineering-portfolio/

The academy's final project: a portfolio builder for the applications you made in this course. Each entry shows a readiness score and what evidence is missing (code link, tests, accessibility check), a skills matrix shows what your portfolio proves and where the gaps are, and the portfolio is written out as a Markdown README and case studies you can publish.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Entries and readiness | Validate portfolio entries and score how ready each one is to share. | browser page |
| 2 | Skills matrix and summary | Show which skills the portfolio proves, where the gaps are, and sort the entries. | browser page |
| 3 | Write and publish | Generate the README and case studies from the data, and move the portfolio as JSON. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-60-professional-application-engineering-portfolio/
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

- **Every entry scores 100.** readiness must check each piece of evidence separately and say what is missing.
- **The README does not match the cards.** Generate both from the same entries and the same sort order.
- **An import adds the same project twice.** Validate each entry against the ones already kept.

## Extension challenges

1. Add screenshots (as links) to each entry and the README.
2. Export the case studies as a single HTML page.
3. Add your own projects from outside the academy.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
