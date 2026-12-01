// catalogue.js · catalogue logic. Pure functions that never change their inputs.

// Products in a category ("all" keeps every product).
function byCategory(products, category) {
  // TODO (stage 1): keep products of the category; "all" keeps everything
  return products;
}

// Products costing at most maxPrice (no limit when maxPrice is null or undefined).
function upToPrice(products, maxPrice) {
  // TODO (stage 1): keep products whose price is at most maxPrice; null or undefined means no limit
  return products;
}

// Products that are in stock.
function inStock(products) {
  // TODO (stage 1): keep products with stock above 0
  return products;
}

// Products whose name contains the query.
function searchByName(products, query) {
  // TODO (stage 2): keep products whose name includes the query, ignoring capitals; an empty query keeps all
  return products;
}

// A sorted copy of the products.
function sortProducts(products, by) {
  // TODO (stage 2): sort a copy: "price-asc", "price-desc", "rating" (best first) or "name"
  return products;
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
