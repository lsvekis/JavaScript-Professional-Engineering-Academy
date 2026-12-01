# Project 16: Recipe and Ingredient Organizer

Level 2 (Core JavaScript Development) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-16-recipe-and-ingredient-organizer/

Find recipes you can cook with what is in the pantry, scale them to any number of servings and build a combined shopping list.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Ingredients and searches | Work with the nested ingredient lists. | browser page |
| 2 | Pantry checks | Compare recipes with the pantry. | browser page |
| 3 | Scale and shop | Scale recipes safely and build a combined shopping list. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-16-recipe-and-ingredient-organizer/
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

- **Scaling a card changes the recipe permanently.** A shallow copy shares the ingredient objects. Map them to new objects with { ...ing, qty }.
- **Pepper appears twice on the shopping list.** Use one Map entry per item and unit and add the quantities.
- **'olive oil' is never in the pantry.** Compare whole item names; the Set must contain 'olive oil' exactly.

## Extension challenges

1. Add tags (vegetarian, quick) and filter by them.
2. Convert units on the shopping list (1000 g → 1 kg).
3. Suggest the recipe that is missing the fewest ingredients.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
