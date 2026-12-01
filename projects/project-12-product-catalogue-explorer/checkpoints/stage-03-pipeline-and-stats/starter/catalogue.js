// catalogue.js · catalogue logic. Pure functions that never change their inputs.

// Products in a category ("all" keeps every product).
function byCategory(products, category) {
  if (category === "all") return products;
  return products.filter((p) => p.category === category);
}

// Products costing at most maxPrice (no limit when maxPrice is null or undefined).
function upToPrice(products, maxPrice) {
  if (maxPrice == null) return products;
  return products.filter((p) => p.price <= maxPrice);
}

// Products that are in stock.
function inStock(products) {
  return products.filter((p) => p.stock > 0);
}

// Products whose name contains the query.
function searchByName(products, query) {
  const q = query.trim().toLowerCase();
  return q === "" ? products : products.filter((p) => p.name.toLowerCase().includes(q));
}

// A sorted copy of the products.
function sortProducts(products, by) {
  const copy = [...products];
  if (by === "price-asc") return copy.sort((a, b) => a.price - b.price);
  if (by === "price-desc") return copy.sort((a, b) => b.price - a.price);
  if (by === "rating") return copy.sort((a, b) => b.rating - a.rating);
  return copy.sort((a, b) => a.name.localeCompare(b.name));
}

// The whole pipeline from one options object. Missing options use defaults.
function applyFilters(products, { category = "all", maxPrice = null, inStockOnly = false, query = "", sort = "name" } = {}) {
  // TODO (stage 3): destructure the options with defaults, then chain the filters and the sort
  return products;
}

// Number of products per category.
function categoryCounts(products) {
  // TODO (stage 3): reduce into { outdoor: 3, ... }
  return {};
}

// Price statistics for a list of products.
function priceStats(products) {
  // TODO (stage 3): return { count, min, max, average } with the average rounded to cents; all 0 for an empty list
  return { count: products.length, min: 0, max: 0, average: 0 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { byCategory, upToPrice, inStock, searchByName, sortProducts, applyFilters, categoryCounts, priceStats };
}
