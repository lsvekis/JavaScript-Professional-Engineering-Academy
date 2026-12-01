// data.js · a fictional shop's stock for practice. Provided.
const ITEMS = [
  { sku: "TEA-01", name: "Green tea (100 g)", qty: 24, reorderLevel: 10, reorderQty: 30, cost: 4.5 },
  { sku: "TEA-02", name: "Black tea (100 g)", qty: 8, reorderLevel: 10, reorderQty: 30, cost: 3.75 },
  { sku: "MUG-01", name: "Ceramic mug", qty: 15, reorderLevel: 5, reorderQty: 12, cost: 6 },
  { sku: "POT-01", name: "Glass teapot", qty: 2, reorderLevel: 3, reorderQty: 6, cost: 18 },
  { sku: "INF-01", name: "Steel infuser", qty: 40, reorderLevel: 15, reorderQty: 50, cost: 2.2 },
];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { ITEMS };
}
