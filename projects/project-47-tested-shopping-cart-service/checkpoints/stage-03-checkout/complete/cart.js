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
  const subtotal = items.reduce((s, i) => s + i.price * i.qty, 0);
  const c = priceCode(code, subtotal, today);
  if (!c.ok) return c;
  const net = subtotal - c.discount;
  const shipping = c.freeShipping || net >= FREE_SHIPPING_FROM || subtotal === 0 ? 0 : SHIPPING;
  const tax = Math.round(net * TAX_RATE);
  return { ok: true, subtotal, discount: c.discount, shipping, tax, total: net + shipping + tax };
}

// Runs one command. today is passed in so tests (and you) can pick the date.
async function runCli(args, { fs, catalog = createCatalog(PRODUCTS), today = new Date().toISOString().slice(0, 10) }) {
  const cart = createCart({ catalog });
  try {
    cart.load(JSON.parse(await fs.readFile("cart.json", "utf8")));
  } catch (e) {
    cart.load([]);
  }
  const save = () => fs.writeFile("cart.json", JSON.stringify(cart.list(), null, 2) + "\n");
  const opt = (name) => (args.includes("--" + name) ? args[args.indexOf("--" + name) + 1] : undefined);
  const [command = "help", a, b] = args;
  const line = (i) => i.qty + " × " + i.name + " @ " + formatCents(i.price) + " = " + formatCents(i.price * i.qty);
  if (command === "products") return { output: PRODUCTS.map((p) => p.id + " " + p.name + " " + formatCents(p.price) + (p.stock ? " (" + p.stock + " in stock)" : " (sold out)")), code: 0 };
  if (command === "add") {
    const r = await cart.add(Number(a), Number(b));
    if (!r.ok) return { output: [r.error], code: 1 };
    await save();
    return { output: ["Cart: " + cart.list().length + " lines, subtotal " + formatCents(cart.subtotal())], code: 0 };
  }
  if (command === "remove") {
    if (!cart.remove(Number(a))) return { output: ["Product " + a + " is not in the cart."], code: 1 };
    await save();
    return { output: ["Removed product " + a + "."], code: 0 };
  }
  if (command === "show" || command === "checkout") {
    if (cart.list().length === 0) return { output: ["The cart is empty."], code: command === "checkout" ? 1 : 0 };
    const t = totals(cart.list(), { code: opt("code"), today: opt("date") || today });
    if (!t.ok) return { output: [t.error], code: 1 };
    const out = [...cart.list().map(line), "Subtotal " + formatCents(t.subtotal)];
    if (t.discount) out.push("Discount -" + formatCents(t.discount));
    out.push("Shipping " + (t.shipping ? formatCents(t.shipping) : "free"), "Tax " + formatCents(t.tax), "Total " + formatCents(t.total));
    return { output: out, code: 0 };
  }
  return { output: ["Commands: products, add <id> <qty>, remove <id>, show, checkout [--code CODE] [--date YYYY-MM-DD]"], code: command === "help" ? 0 : 1 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PRODUCTS, CODES, SHIPPING, FREE_SHIPPING_FROM, TAX_RATE, createCatalog, formatCents, priceCode, createCart, totals, runCli };
}
