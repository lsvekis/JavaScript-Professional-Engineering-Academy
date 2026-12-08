# Project 53: AI-Assisted Document Analysis Application

Level 6 (Application Development Mastery) · browser+optional-ai · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-53-ai-assisted-document-analysis-application/

Analyse fictional documents: word counts, keywords, emails, dates and amounts are computed locally; a summary and a sentiment come from an AI provider. The provider is injected (an offline fixture by default, the academy's practice AI on the website), failures fall back to the fixture, and every summary is checked against the document before it is trusted.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Local analysis first | Compute everything that does not need AI: counts, keywords and facts. | browser page |
| 2 | Providers and fallback | Call AI through injected providers and fall back when one fails. | browser page |
| 3 | Verify and recover | Check AI output against the source and show recovery to the user. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-53-ai-assisted-document-analysis-application/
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

- **The practice AI option is disabled.** It only works on the academy website, where the sandbox answers https://api.example.com. The fixture works everywhere.
- **A 429 error after a few clicks.** The practice AI allows five requests per run; runTask falls back to the fixture.
- **A correct summary fails the check.** Compare numbers without commas: $4,500 and 4500 are the same number.

## Extension challenges

1. Add a 'tags' panel that uses runTask(…, 'tags').
2. Cache AI results per document text so repeated clicks make no request.
3. Show the check problems next to the words they refer to.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
