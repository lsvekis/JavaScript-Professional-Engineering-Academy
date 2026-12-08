# Project 35: Real-Time Search Interface

Level 4 (Advanced JavaScript) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-35-real-time-search-interface/

Search-as-you-type over a fictional book catalogue: results are ranked, typing is debounced, stale requests are cancelled, matches are highlighted safely and the list works from the keyboard.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Match and rank | Find and rank matches and draw them as a listbox. | browser page |
| 2 | Debounce and cancel | Search when typing pauses and cancel searches that are no longer needed. | browser page |
| 3 | Highlight and keyboard | Highlight matches safely and make the results keyboard friendly. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-35-real-time-search-interface/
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

- **Old results replace new ones.** Abort the previous controller before starting a search and ignore AbortError.
- **A query like 'c++' throws 'Invalid regular expression'.** Escape special characters before building the RegExp.
- **Arrow keys scroll the page.** Call event.preventDefault() when you handle the key.

## Extension challenges

1. Cache results per query so going back is instant.
2. Show 'Searching…' while a search is in flight.
3. Remember the last five searches.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
