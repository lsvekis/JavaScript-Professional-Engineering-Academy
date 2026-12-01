// cart.js · cart state. Prices are whole cents so sums never pick up floating-point errors.

// Fictional products. Prices are in cents.
const PRODUCTS = [
  { id: "p1", name: "Notebook", price: 450 },
  { id: "p2", name: "Gel pens (3 pack)", price: 325 },
  { id: "p3", name: "Desk lamp", price: 2499 },
  { id: "p4", name: "Sticky notes", price: 199 },
];
const SAMPLE_CART = [{ id: "p1", qty: 2 }, { id: "p4", qty: 1 }];
const MAX_QTY = 10;
const SHIPPING = 399;
const FREE_SHIPPING_FROM = 3000;
const CODES = {
  SAVE10: { type: "percent", value: 10 },
  FIVEOFF: { type: "fixed", value: 500, min: 2000 },
};

// Formats cents for display.
function formatMoney(cents) {
  return "$" + (cents / 100).toFixed(2);
}

// Joins the cart with the product list.
function cartLines(cart, products) {
  const lines = [];
  for (const item of cart) {
    const p = products.find((x) => x.id === item.id);
    if (p) lines.push({ id: p.id, name: p.name, price: p.price, qty: item.qty, total: p.price * item.qty });
  }
  return lines;
}

// Sum of the line totals in cents.
function subtotal(lines) {
  return lines.reduce((sum, l) => sum + l.total, 0);
}

// Adds one of a product.
function addToCart(cart, id) {
  if (cart.some((i) => i.id === id)) {
    return cart.map((i) => (i.id === id ? { ...i, qty: Math.min(i.qty + 1, MAX_QTY) } : i));
  }
  return [...cart, { id, qty: 1 }];
}

// Sets a line's quantity.
function setQty(cart, id, qty) {
  if (!Number.isInteger(qty)) return cart;
  if (qty <= 0) return removeFromCart(cart, id);
  return cart.map((i) => (i.id === id ? { ...i, qty: Math.min(qty, MAX_QTY) } : i));
}

// Removes a line.
function removeFromCart(cart, id) {
  return cart.filter((i) => i.id !== id);
}

// Checks a discount code against a subtotal.
function applyCode(code, sub) {
  const name = code.trim().toUpperCase();
  const rule = CODES[name];
  if (!rule) return { ok: false, discount: 0, message: "That code is not valid." };
  if (rule.min && sub < rule.min) return { ok: false, discount: 0, message: name + " needs a subtotal of " + formatMoney(rule.min) + "." };
  if (rule.type === "percent") return { ok: true, discount: Math.round((sub * rule.value) / 100), message: name + ": " + rule.value + "% off." };
  return { ok: true, discount: Math.min(rule.value, sub), message: name + ": " + formatMoney(rule.value) + " off." };
}

// Final totals in cents.
function totals(sub, discount) {
  const after = sub - discount;
  const shipping = sub === 0 || after >= FREE_SHIPPING_FROM ? 0 : SHIPPING;
  return { subtotal: sub, discount, shipping, total: after + shipping };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PRODUCTS, SAMPLE_CART, MAX_QTY, SHIPPING, FREE_SHIPPING_FROM, CODES, formatMoney, cartLines, subtotal, addToCart, setQty, removeFromCart, applyCode, totals };
}
