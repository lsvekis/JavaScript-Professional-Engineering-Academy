# Project 13: Student Performance Analyzer

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-13-student-performance-analyzer/

Analyse a class's results: averages per student and per subject, rankings, a grade distribution and students who need support.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Averages and letters | Average each student's scores and give a letter. | browser page |
| 2 | Ranking and distribution | Rank students and count letters. | browser page |
| 3 | Subjects and support | Average each subject and find students who need support. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-13-student-performance-analyzer/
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

- **Every letter count is NaN.** Start reduce with { A: 0, B: 0, C: 0, D: 0, F: 0 }.
- **The ranking changes the order of other tables.** Sort a copy of the summaries.
- **weakestSubject returns an array.** reduce returns the [subject, score] entry; take [0].

## Extension challenges

1. Add a fourth subject to data.js and check nothing else needs to change.
2. Show each student's strongest subject too.
3. Highlight students whose score dropped below the class average in any subject.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
