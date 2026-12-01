# Project 19: Survey Results Analyzer

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-19-survey-results-analyzer/

Summarise survey responses: average and distribution of ratings, feature popularity, a Net Promoter Score, the most common comment words and team comparisons.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Ratings | Average answers and count the ratings. | browser page |
| 2 | Features and NPS | Rank features and calculate the Net Promoter Score. | browser page |
| 3 | Words and teams | Find common comment words and compare teams. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-19-survey-results-analyzer/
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

- **'reports' and 'Reports' are counted separately.** Lower-case comments before splitting.
- **Empty strings appear as words.** Splitting on punctuation leaves empty pieces; skip words under 3 letters.
- **NPS is a fraction.** Multiply by 100 and round.

## Extension challenges

1. Show the NPS for each team.
2. Let the user add stop words in the page.
3. Show two-word phrases (bigrams) as well as single words.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
