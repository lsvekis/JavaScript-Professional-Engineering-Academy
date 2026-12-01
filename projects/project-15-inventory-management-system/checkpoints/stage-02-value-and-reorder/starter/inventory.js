// inventory.js · inventory logic. Pure functions that return new data instead of changing the old.

// The item with a SKU (ignoring capitals), or undefined.
function findItem(items, sku) {
  return items.find((i) => i.sku === sku.trim().toUpperCase());
}

// Changes one item's quantity by delta. Returns { ok: true, items } (new array) or { ok: false, error }.
function adjustStock(items, sku, delta) {
  const item = findItem(items, sku);
  if (!item) return { ok: false, error: "Unknown SKU." };
  if (item.qty + delta < 0) return { ok: false, error: "Only " + item.qty + " in stock." };
  return { ok: true, items: items.map((i) => (i === item ? { ...i, qty: i.qty + delta } : i)) };
}

// Total value of the stock at cost.
function stockValue(items) {
  // TODO (stage 2): sum qty × cost with reduce, rounded to cents
  return 0;
}

// Items that need reordering.
function lowStock(items) {
  // TODO (stage 2): items whose qty is at or below their reorderLevel
  return [];
}

// What to order: [{ sku, name, order }].
function reorderList(items) {
  // TODO (stage 2): for each low item: { sku, name, order: reorderQty }
  return [];
}

// Receives several lines [{ sku, qty }] at once. All or nothing.
function receiveShipment(items, lines) {
  // TODO (stage 3): apply each { sku, qty } line with adjustStock; stop and return the first error; otherwise { ok: true, items }
  return { ok: false, error: "Not written yet." };
}

// Checks the change typed in the form. Returns { ok: true, value } or { ok: false, error }.
function parseDelta(text) {
  // TODO (stage 3): the text must be a whole number other than 0
  return { ok: true, value: Number(text) };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { findItem, adjustStock, stockValue, lowStock, reorderList, receiveShipment, parseDelta };
}
