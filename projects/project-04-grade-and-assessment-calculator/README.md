# Project 4: Grade and Assessment Calculator

Level 1 (JavaScript Foundations) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-04-grade-and-assessment-calculator/

Turn assessment scores into percentages, a weighted course grade and a letter, and work out the mark needed on the final exam.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Percentages and weights | Turn scores into percentages and weighted points. | browser page |
| 2 | Letters and grade points | Turn a percentage into a letter and grade points. | browser page |
| 3 | Final exam and validation | Calculate the score needed on the final and reject impossible scores. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-04-grade-and-assessment-calculator/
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

- **The letter for 89.95% is A.** Round once, in percentage or courseSoFar, and compare the rounded value.
- **Needed shows a number above 100.** Return -1 when the needed percentage is above 100.
- **The course grade is NaN.** courseSoFar divided by 0; return 0 when no weight is completed.

## Extension challenges

1. Add a third marked assessment row.
2. Show the letter needed for each target from 60 to 90 in a loop.
3. Use plus and minus letters (B+ at 87 and above) and test the new boundaries.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
