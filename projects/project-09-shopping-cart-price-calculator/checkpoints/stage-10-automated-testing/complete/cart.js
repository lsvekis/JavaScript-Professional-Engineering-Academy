// cart.js · Shopping cart logic (final version). Pure functions with no DOM access,
// so the same file runs in the browser and in Node.js tests.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function addItem(cart, id, quantity = 1) {
  const existing = cart.find((item) => item.id === id);
  if (existing) {
    return cart.map((item) => (item.id === id ? { ...item, quantity: Math.min(99, item.quantity + quantity) } : item));
  }
  return [...cart, { id, quantity }];
}

function removeItem(cart, id) {
  return cart.filter((item) => item.id !== id);
}

function setQuantity(cart, id, quantity) {
  if (!Number.isInteger(quantity) || quantity < 0 || quantity > 99) {
    throw new RangeError("Quantity must be a whole number from 0 to 99");
  }
  if (quantity === 0) return removeItem(cart, id);
  return cart.map((item) => (item.id === id ? { ...item, quantity } : item));
}

function lineItems(cart, products) {
  return cart
    .filter((item) => item.quantity > 0)
    .map((item) => {
      const product = products.find((p) => p.id === item.id);
      if (!product) throw new Error("Unknown product: " + item.id);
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

if (typeof module !== "undefined" && module.exports) {
  module.exports = { roundMoney, addItem, removeItem, setQuantity, lineItems, totals, DISCOUNT_CODES };
}
