// Stage 4 · Array transformations (map, filter, find, reduce)
// Editable product data. Change a price here (or use the product editor on the website) and run again.
const PRODUCTS = [
  { id: "A", name: "Product A", price: 25 },
  { id: "B", name: "Product B", price: 40 },
  { id: "C", name: "Product C", price: 15 },
];

function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function addItem(cart, id, quantity = 1) {
  // TODO: return a NEW array. If the id exists, map it to a copy with a larger quantity;
  // otherwise return [...cart, { id, quantity }]. Do not change the original cart.
}

function removeItem(cart, id) {
  // TODO: return a new array without the item (use filter)
}

function setQuantity(cart, id, quantity) {
  if (quantity <= 0) return removeItem(cart, id);
  return cart.map((item) => (item.id === id ? { ...item, quantity } : item));
}

function lineItems(cart, products) {
  // TODO: filter out zero quantities, then map each item to
  // { id, name, price, quantity, total } using products.find(...)
}

const DISCOUNT_CODES = { SAVE10: 10 };

function totals(cart, products, discountCode = "", taxRate = 0.1) {
  const lines = lineItems(cart, products);
  // TODO: subtotal = reduce over lines adding line.total (rounded)
  const subtotal = 0;
  const percent = DISCOUNT_CODES[discountCode] || 0;
  const discount = roundMoney(subtotal * percent / 100);
  const tax = roundMoney((subtotal - discount) * taxRate);
  const total = roundMoney(subtotal - discount + tax);
  return { lines, subtotal, discount, tax, total };
}

let cart = [];
cart = addItem(cart, "A");
cart = addItem(cart, "A");
cart = addItem(cart, "B");
const summary = totals(cart, PRODUCTS, "SAVE10");
console.table(summary.lines);
console.log("Subtotal:", summary.subtotal, "Discount:", summary.discount, "Tax:", summary.tax, "Total:", summary.total);
