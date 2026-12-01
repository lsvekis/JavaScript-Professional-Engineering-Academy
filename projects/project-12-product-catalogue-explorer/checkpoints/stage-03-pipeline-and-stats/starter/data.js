// data.js · fictional product catalogue for practice. Provided.
const PRODUCTS = [
  { id: "p1", name: "Trail Backpack", category: "outdoor", price: 89, rating: 4.6, stock: 12 },
  { id: "p2", name: "Camping Stove", category: "outdoor", price: 45, rating: 4.1, stock: 0 },
  { id: "p3", name: "Desk Lamp", category: "home", price: 32, rating: 4.4, stock: 25 },
  { id: "p4", name: "Wool Blanket", category: "home", price: 59, rating: 4.8, stock: 7 },
  { id: "p5", name: "Water Bottle", category: "outdoor", price: 18, rating: 4.3, stock: 40 },
  { id: "p6", name: "Notebook Set", category: "office", price: 12, rating: 3.9, stock: 60 },
  { id: "p7", name: "Ergonomic Chair", category: "office", price: 249, rating: 4.5, stock: 3 },
  { id: "p8", name: "Plant Pot", category: "home", price: 15, rating: 4.0, stock: 0 },
];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PRODUCTS };
}
