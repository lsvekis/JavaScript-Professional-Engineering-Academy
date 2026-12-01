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
  const have = new Set(pantry);
  return recipe.ingredients.map((ing) => ing.item).filter((item) => !have.has(item));
}

// Names of the recipes that can be made with the pantry.
function makeable(recipes, pantry) {
  return recipes.filter((r) => missingFor(r, pantry).length === 0).map((r) => r.name);
}

// A copy of the recipe for a different number of servings. The original is not changed.
function scaleRecipe(recipe, servings) {
  const factor = servings / recipe.servings;
  return { ...recipe, servings, ingredients: recipe.ingredients.map((ing) => ({ ...ing, qty: Math.round(ing.qty * factor * 100) / 100 })) };
}

// One shopping list for several recipes: the missing ingredients, quantities added together.
function shoppingList(recipes, pantry) {
  const have = new Set(pantry);
  const totals = new Map();
  for (const r of recipes) {
    for (const { item, qty, unit } of r.ingredients) {
      if (have.has(item)) continue;
      const key = item + "|" + unit;
      totals.set(key, { item, unit, qty: (totals.get(key)?.qty ?? 0) + qty });
    }
  }
  return [...totals.values()].map(({ item, qty, unit }) => ({ item, qty, unit })).sort((a, b) => a.item.localeCompare(b.item));
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { allIngredients, recipesWith, quickRecipes, missingFor, makeable, scaleRecipe, shoppingList };
}
