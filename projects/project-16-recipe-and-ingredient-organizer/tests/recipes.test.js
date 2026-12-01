// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/data.js")), require(path.join(__dirname, "../solution/recipes.js")));
const { RECIPES, allIngredients, makeable, missingFor, quickRecipes, recipesWith, scaleRecipe, shoppingList } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Every ingredient once, sorted", () => {
  same(allIngredients(RECIPES), ["bread", "cheese", "egg", "garlic", "olive oil", "pasta", "pepper", "rice", "tomato"]);
});
test("Stage 1: Recipes with garlic", () => {
  same(recipesWith(RECIPES, 'garlic').map((r) => r.name), ["Tomato Pasta", "Garlic Rice", "Pepper Stir-fry"]);
});
test("Stage 1: Quick recipes", () => {
  same([quickRecipes(RECIPES, 15).map((r) => r.id), quickRecipes(RECIPES, 18).length], [["r2", "r4"], 3]);
});
test("Stage 2: Missing ingredients", () => {
  same([missingFor(RECIPES[0], ['egg', 'cheese', 'bread', 'garlic', 'rice']), missingFor(RECIPES[3], ['bread', 'cheese'])], [["pasta", "tomato", "olive oil"], []]);
});
test("Stage 2: Makeable recipes", () => {
  same([makeable(RECIPES, ['egg', 'cheese', 'bread', 'garlic', 'rice']), makeable(RECIPES, ['egg', 'cheese', 'bread', 'garlic', 'rice', 'pepper'])], [["Cheese Toast"], ["Veggie Omelette", "Cheese Toast", "Pepper Stir-fry"]]);
});
test("Stage 2: An empty pantry makes nothing", () => {
  same(makeable(RECIPES, []), []);
});
test("Stage 3: Scaling for 3", () => {
  same(scaleRecipe(RECIPES[0], 3).ingredients.map((i) => i.qty), [300, 4.5, 3, 3]);
});
test("Stage 3: Scaling does not change the original (deep copy)", () => {
  same((scaleRecipe(RECIPES[0], 6), [RECIPES[0].servings, RECIPES[0].ingredients[0].qty]), [2, 200]);
});
test("Stage 3: Scaling rounds to 2 decimals", () => {
  same(scaleRecipe(RECIPES[2], 3).ingredients[1].qty, 4.5);
});
test("Stage 3: Shopping list for two recipes", () => {
  same(shoppingList([RECIPES[2], RECIPES[4]], ['egg', 'cheese', 'bread', 'garlic', 'rice']), [{"item": "olive oil", "qty": 1, "unit": "tbsp"}, {"item": "pepper", "qty": 2, "unit": "pcs"}]);
});
test("Stage 3: Repeated ingredients are added together", () => {
  same(shoppingList([RECIPES[1], RECIPES[4]], ['egg']), [{"item": "cheese", "qty": 30, "unit": "g"}, {"item": "garlic", "qty": 1, "unit": "cloves"}, {"item": "pepper", "qty": 3, "unit": "pcs"}, {"item": "rice", "qty": 150, "unit": "g"}]);
});
