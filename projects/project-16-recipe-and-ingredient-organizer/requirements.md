# Recipe and Ingredient Organizer: requirements

## Problem

A household keeps recipes with ingredient lists. They want to tick what is in the pantry and see what they can cook right now, scale a recipe for guests without changing the original, and get one shopping list for several recipes that adds up repeated ingredients.

## User stories

- As a cook, I want to see what I can make with eggs, cheese, bread, garlic and rice.
- As a host, I want Tomato Pasta for 3 instead of 2.
- As a shopper, I want one list for the week's recipes.

## Functional requirements

1. List every ingredient once, sorted.
2. Find recipes that use an ingredient, and quick recipes under a time limit.
3. List the ingredients a recipe is missing from the pantry and the recipes that can be made now.
4. Scale a recipe to a number of servings without changing the original (deep copy).
5. Combine the missing ingredients of several recipes into one shopping list, adding quantities of the same item and unit.

## Acceptance criteria

- [ ] With the default pantry, only Cheese Toast can be made.
- [ ] Tomato Pasta for 3 needs 300 g pasta and 4.5 tomatoes.
- [ ] The shopping list for Garlic Rice and Pepper Stir-fry is 1 tbsp olive oil and 2 pcs pepper.
