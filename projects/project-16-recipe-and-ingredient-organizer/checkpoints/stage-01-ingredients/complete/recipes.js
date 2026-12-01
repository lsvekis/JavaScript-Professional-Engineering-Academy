// recipes.js · recipe logic. Pure functions over nested arrays and objects.

// Every ingredient used by the recipes, once each, sorted.
function allIngredients(recipes) {
  const items = new Set();
  for (const r of recipes) for (const ing of r.ingredients) items.add(ing.item);
  return [...items].sort();
}

// Recipes that use an ingredient.
function recipesWith(recipes, item) {
  return recipes.filter((r) => r.ingredients.some((ing) => ing.item === item));
}

// Recipes ready in maxMinutes or less.
function quickRecipes(recipes, maxMinutes) {
  return recipes.filter((r) => r.minutes <= maxMinutes);
}

// Ingredient items a recipe needs that are not in the pantry.
function missingFor(recipe, pantry) {
  // TODO (stage 2): make a Set of the pantry; return the items of the recipe that are not in it
  return recipe.ingredients.map((ing) => ing.item);
}

// Names of the recipes that can be made with the pantry.
function makeable(recipes, pantry) {
  // TODO (stage 2): names of the recipes with nothing missing
  return [];
}

// A copy of the recipe for a different number of servings. The original is not changed.
function scaleRecipe(recipe, servings) {
  // TODO (stage 3): factor = servings ÷ recipe.servings; return a NEW recipe with NEW ingredient objects, qty rounded to 2 decimals
  return recipe;
}

// One shopping list for several recipes: the missing ingredients, quantities added together.
function shoppingList(recipes, pantry) {
  // TODO (stage 3): use a Map keyed by "item|unit" to add up the missing ingredients of every recipe; return [{ item, qty, unit }] sorted by item
  return [];
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { allIngredients, recipesWith, quickRecipes, missingFor, makeable, scaleRecipe, shoppingList };
}
