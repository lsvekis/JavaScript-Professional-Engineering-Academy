// Stage 4 · Array transformations (map, filter, find, reduce)
// Editable product data. Change a price here (or use the product editor on the website) and run again.
const PRODUCTS = [
  { id: "A", name: "Product A", price: 25 },
  { id: "B", name: "Product B", price: 40 },
  { id: "C", name: "Product C", price: 15 },
];

// cart.js · pure functions: they never change their inputs, they return new values.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function addItem(cart, id, quantity = 1) {
  const existing = cart.find((item) => item.id === id);
  if (existing) {
    return cart.map((item) => (item.id === id ? { ...item, quantity: item.quantity + quantity } : item));
  }
  return [...cart, { id, quantity }];
}

function removeItem(cart, id) {
  return cart.filter((item) => item.id !== id);
}

function setQuantity(cart, id, quantity) {
  if (quantity <= 0) return removeItem(cart, id);
  return cart.map((item) => (item.id === id ? { ...item, quantity } : item));
}

function lineItems(cart, products) {
  return cart
    .filter((item) => item.quantity > 0)
    .map((item) => {
      const product = products.find((p) => p.id === item.id);
      return { id: item.id, name: product.name, price: product.price, quantity: item.quantity, total: roundMoney(product.price * item.quantity) };
    });
}

const DISCOUNT_CODES = { SAVE10: 10 };

function totals(cart, products, discountCode = "", taxRate = 0.1) {
  const lines = lineItems(cart, products);
  const subtotal = roundMoney(lines.reduce((sum, line) => sum + line.total, 0));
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
