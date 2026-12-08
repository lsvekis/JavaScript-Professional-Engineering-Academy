// cart.js · a shopping cart service designed for testing: money in cents, a catalog and a clock that are passed in, and pure pricing rules.

// Fictional catalog (prices in cents).
const PRODUCTS = [
  { id: 1, name: "Desk lamp", price: 2499, stock: 12 },
  { id: 2, name: "Notebook", price: 450, stock: 40 },
  { id: 3, name: "Water bottle", price: 1200, stock: 0 },
  { id: 4, name: "Gel pens", price: 325, stock: 25 },
];
const CODES = {
  SAVE10: { type: "percent", value: 10, expires: "2026-12-31" },
  FIVEOFF: { type: "fixed", value: 500, min: 2000 },
  FREESHIP: { type: "shipping" },
};
const SHIPPING = 499;
const FREE_SHIPPING_FROM = 5000;
const TAX_RATE = 0.13;
// A catalog backed by an array. Tests pass their own fake with the same get(id) method.
const createCatalog = (products) => ({ async get(id) { return products.find((p) => p.id === id) || null; } });

// 1250 → "$12.50"
function formatCents(cents) {
  const sign = cents < 0 ? "-" : "";
  const abs = Math.abs(cents);
  return sign + "$" + Math.floor(abs / 100) + "." + String(abs % 100).padStart(2, "0");
}

// What a code is worth for this subtotal on this day.
function priceCode(code, subtotal, today, codes = CODES) {
  if (!code) return { ok: true, discount: 0, freeShipping: false };
  const key = code.toUpperCase();
  const rule = codes[key];
  if (!rule) return { ok: false, error: "Unknown code: " + code };
  if (rule.expires && today > rule.expires) return { ok: false, error: "Code " + key + " expired on " + rule.expires + "." };
  if (rule.min && subtotal < rule.min) return { ok: false, error: key + " needs a subtotal of " + formatCents(rule.min) + "." };
  if (rule.type === "shipping") return { ok: true, discount: 0, freeShipping: true };
  const raw = rule.type === "percent" ? Math.round((subtotal * rule.value) / 100) : rule.value;
  return { ok: true, discount: Math.min(raw, subtotal), freeShipping: false };
}

// A cart that gets products from the catalog it is given.
function createCart({ catalog }) {
  let items = [];
  return {
    async add(id, qty) {
      if (!Number.isInteger(qty) || qty < 1 || qty > 20) return { ok: false, error: "Quantity must be a whole number from 1 to 20." };
      const product = await catalog.get(id);
      if (!product) return { ok: false, error: "No product with id " + id + "." };
      const inCart = items.find((i) => i.id === id);
      const wanted = qty + (inCart ? inCart.qty : 0);
      if (wanted > product.stock) return { ok: false, error: "Only " + product.stock + " " + product.name + " in stock." };
      items = inCart ? items.map((i) => (i.id === id ? { ...i, qty: wanted } : i)) : [...items, { id, name: product.name, price: product.price, qty }];
      return { ok: true, qty: wanted };
    },
    remove(id) {
      const before = items.length;
      items = items.filter((i) => i.id !== id);
      return items.length < before;
    },
    list() {
      return items.map((i) => ({ ...i }));
    },
    subtotal() {
      return items.reduce((s, i) => s + i.price * i.qty, 0);
    },
    load(saved) {
      items = saved.map((i) => ({ ...i }));
    },
  };
}

// The receipt numbers, all in cents.
function totals(items, { code, today }) {
  // TODO (stage 3): subtotal; priceCode (stop on error); shipping 0 when the code frees it or the discounted subtotal >= FREE_SHIPPING_FROM, otherwise SHIPPING; tax = round((subtotal - discount) × TAX_RATE); total
  return { ok: false, error: "Not written yet." };
}

// Runs one command. today is passed in so tests (and you) can pick the date.
async function runCli(args, { fs, catalog = createCatalog(PRODUCTS), today = new Date().toISOString().slice(0, 10) }) {
  // TODO (stage 3): cart.json holds the items; commands products, add <id> <qty>, remove <id>, show, checkout [--code C] [--date D]; today defaults to the date passed in
  return { output: ["runCli is not written yet."], code: 1 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PRODUCTS, CODES, SHIPPING, FREE_SHIPPING_FROM, TAX_RATE, createCatalog, formatCents, priceCode, createCart, totals, runCli };
}
