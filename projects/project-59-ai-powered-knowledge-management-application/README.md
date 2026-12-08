# Project 59: AI-Powered Knowledge Management Application

Level 6 (Application Development Mastery) · browser+optional-ai · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-59-ai-powered-knowledge-management-application/

A team handbook as linked notes: [[wiki links]] connect notes, every note shows its backlinks and missing pages, a TF-IDF index ranks search results, and questions are answered from the best-matching notes with numbered citations. The answer comes from an offline fixture by default or the academy's practice AI on the website, and every citation is checked before the answer is shown.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Links and backlinks | Connect notes with wiki links and show what links where. | browser page |
| 2 | A search index | Rank notes with TF-IDF and add new notes. | browser page |
| 3 | Answers with citations | Answer questions from the notes, cite the sources and check the citations. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-59-ai-powered-knowledge-management-application/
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

- **Backlinks are empty after adding a note.** Rebuild the graph and the index after every change (refresh()).
- **Common words dominate search.** The idf part lowers words that appear in many notes; check df and N.
- **The answer has no citations.** verifyAnswer reports it; never show an uncited answer as fact.

## Extension challenges

1. Highlight the query words in snippets.
2. Show a small graph of the open note and its neighbours.
3. Let the answerer refuse when the best search score is too low.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
