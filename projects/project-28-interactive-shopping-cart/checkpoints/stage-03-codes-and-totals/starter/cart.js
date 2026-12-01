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
  // TODO (stage 3): normalise the code (trim, upper case); unknown → not valid; below min → explain the minimum; percent → rounded share; fixed → value. Return { ok, discount, message }
  return { ok: false, discount: 0, message: "" };
}

// Final totals in cents.
function totals(sub, discount) {
  // TODO (stage 3): shipping is 0 for an empty cart or when subtotal - discount reaches FREE_SHIPPING_FROM, otherwise SHIPPING; return { subtotal, discount, shipping, total }
  return { subtotal: sub, discount, shipping: 0, total: sub - discount };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PRODUCTS, SAMPLE_CART, MAX_QTY, SHIPPING, FREE_SHIPPING_FROM, CODES, formatMoney, cartLines, subtotal, addToCart, setQty, removeFromCart, applyCode, totals };
}
