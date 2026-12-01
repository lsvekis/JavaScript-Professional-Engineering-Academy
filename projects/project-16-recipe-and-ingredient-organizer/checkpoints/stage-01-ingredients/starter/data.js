// data.js · fictional recipes for practice. Provided.
const RECIPES = [
  { id: "r1", name: "Tomato Pasta", servings: 2, minutes: 20, ingredients: [{ item: "pasta", qty: 200, unit: "g" }, { item: "tomato", qty: 3, unit: "pcs" }, { item: "garlic", qty: 2, unit: "cloves" }, { item: "olive oil", qty: 2, unit: "tbsp" }] },
  { id: "r2", name: "Veggie Omelette", servings: 1, minutes: 10, ingredients: [{ item: "egg", qty: 3, unit: "pcs" }, { item: "pepper", qty: 1, unit: "pcs" }, { item: "cheese", qty: 30, unit: "g" }] },
  { id: "r3", name: "Garlic Rice", servings: 2, minutes: 25, ingredients: [{ item: "rice", qty: 150, unit: "g" }, { item: "garlic", qty: 3, unit: "cloves" }, { item: "olive oil", qty: 1, unit: "tbsp" }] },
  { id: "r4", name: "Cheese Toast", servings: 1, minutes: 8, ingredients: [{ item: "bread", qty: 2, unit: "slices" }, { item: "cheese", qty: 40, unit: "g" }] },
  { id: "r5", name: "Pepper Stir-fry", servings: 2, minutes: 18, ingredients: [{ item: "rice", qty: 150, unit: "g" }, { item: "pepper", qty: 2, unit: "pcs" }, { item: "garlic", qty: 1, unit: "cloves" }, { item: "egg", qty: 1, unit: "pcs" }] },
];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { RECIPES };
}
