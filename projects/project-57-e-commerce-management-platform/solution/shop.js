// shop.js · a shop back office: inventory rules, promotion strategies, order pricing in cents, an order state machine that reserves and returns stock, and a sales report.

// Fictional products (prices in cents) and orders.
const PRODUCTS = [
  {
    "sku": "LAMP",
    "name": "Desk lamp",
    "price": 2499,
    "stock": 12,
    "category": "home",
    "reorderAt": 5
  },
  {
    "sku": "NOTE",
    "name": "Notebook",
    "price": 450,
    "stock": 40,
    "category": "office",
    "reorderAt": 15
  },
  {
    "sku": "MUG",
    "name": "Camping mug",
    "price": 975,
    "stock": 4,
    "category": "outdoor",
    "reorderAt": 5
  },
  {
    "sku": "PENS",
    "name": "Gel pens",
    "price": 325,
    "stock": 25,
    "category": "office",
    "reorderAt": 10
  },
  {
    "sku": "POT",
    "name": "Plant pot",
    "price": 1500,
    "stock": 3,
    "category": "home",
    "reorderAt": 3
  }
];
const ORDERS = [
  {
    "id": "o1001",
    "customer": "Ada Park",
    "date": "2026-06-01",
    "status": "pending",
    "promo": "NONE",
    "items": [
      {
        "sku": "LAMP",
        "qty": 1
      },
      {
        "sku": "NOTE",
        "qty": 2
      }
    ]
  },
  {
    "id": "o1002",
    "customer": "Ben Ito",
    "date": "2026-06-02",
    "status": "paid",
    "promo": "BULK",
    "items": [
      {
        "sku": "PENS",
        "qty": 10
      },
      {
        "sku": "NOTE",
        "qty": 5
      }
    ]
  },
  {
    "id": "o1003",
    "customer": "Cy Moreau",
    "date": "2026-06-03",
    "status": "shipped",
    "promo": "SAVE10",
    "items": [
      {
        "sku": "POT",
        "qty": 2
      }
    ]
  },
  {
    "id": "o1004",
    "customer": "Dee Rao",
    "date": "2026-06-04",
    "status": "pending",
    "promo": "NONE",
    "items": [
      {
        "sku": "MUG",
        "qty": 6
      }
    ]
  },
  {
    "id": "o1005",
    "customer": "Eli Shaw",
    "date": "2026-06-05",
    "status": "delivered",
    "promo": "SHIPFREE",
    "items": [
      {
        "sku": "LAMP",
        "qty": 2
      }
    ]
  }
];
const SHIPPING = 599;
const FREE_SHIPPING_FROM = 5000;
const TAX_RATE = 0.13;
const FLOW = { pending: ["paid", "cancelled"], paid: ["shipped", "refunded"], shipped: ["delivered"], delivered: ["refunded"], cancelled: [], refunded: [] };
const COUNTED = ["paid", "shipped", "delivered"];

// What needs reordering.
function lowStock(products) {
  return products.filter((p) => p.stock <= p.reorderAt).map((p) => ({ sku: p.sku, name: p.name, stock: p.stock }));
}

// Adds stock (pure).
function restock(products, sku, qty) {
  if (!Number.isInteger(qty) || qty <= 0) throw new Error("Restock with a whole number above 0.");
  return products.map((p) => (p.sku === sku ? { ...p, stock: p.stock + qty } : p));
}

// Takes (or with sign -1, returns) stock for order items. All or nothing.
function reserveStock(products, items, sign = 1) {
  for (const item of items) {
    const p = products.find((x) => x.sku === item.sku);
    if (!p) throw new Error("Unknown product " + item.sku + ".");
    if (sign > 0 && p.stock < item.qty) throw new Error("Only " + p.stock + " left of " + p.name + ".");
  }
  return products.map((p) => {
    const qty = items.filter((i) => i.sku === p.sku).reduce((s, i) => s + i.qty, 0);
    return qty ? { ...p, stock: p.stock - sign * qty } : p;
  });
}

// Factory for promotion strategies.
function makePromos() {
  const sum = (lines) => lines.reduce((s, l) => s + l.total, 0);
  return {
    NONE: { label: "No promotion", discount: () => 0, freeShipping: false },
    SAVE10: { label: "10% off", discount: (lines) => Math.round(sum(lines) * 0.1), freeShipping: false },
    BULK: { label: "15% off lines of 5 or more", discount: (lines) => lines.filter((l) => l.qty >= 5).reduce((s, l) => s + Math.round(l.total * 0.15), 0), freeShipping: false },
    SHIPFREE: { label: "Free shipping", discount: () => 0, freeShipping: true },
  };
}

const PROMOS = makePromos();

// Prices an order in cents.
function priceOrder(order, products) {
  const promo = PROMOS[order.promo || "NONE"];
  if (!promo) throw new Error('Unknown promo code "' + order.promo + '".');
  const lines = order.items.map((i) => {
    const p = products.find((x) => x.sku === i.sku);
    if (!p) throw new Error("Unknown product " + i.sku + ".");
    return { sku: p.sku, name: p.name, qty: i.qty, unit: p.price, total: p.price * i.qty };
  });
  const subtotal = lines.reduce((s, l) => s + l.total, 0);
  const discount = promo.discount(lines);
  const net = subtotal - discount;
  const shipping = promo.freeShipping || net >= FREE_SHIPPING_FROM ? 0 : SHIPPING;
  const tax = Math.round(net * TAX_RATE);
  return { lines, subtotal, discount, shipping, tax, total: net + shipping + tax };
}

// The only way an order changes status.
function transition(order, to, products) {
  if (!(FLOW[order.status] || []).includes(to)) throw new Error("Cannot change an order from " + order.status + " to " + to + ".");
  let next = products;
  if (to === "paid") next = reserveStock(products, order.items);
  if (to === "refunded" && order.status === "paid") next = reserveStock(products, order.items, -1);
  return { order: { ...order, status: to }, products: next };
}

// The sales report.
function salesReport(orders, products) {
  const counted = orders.filter((o) => COUNTED.includes(o.status));
  const revenue = counted.reduce((s, o) => s + priceOrder(o, products).total, 0);
  const units = {};
  for (const o of counted) for (const i of o.items) units[i.sku] = (units[i.sku] || 0) + i.qty;
  const [sku, qty] = Object.entries(units).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))[0] || [null, 0];
  const byStatus = {};
  for (const o of orders) byStatus[o.status] = (byStatus[o.status] || 0) + 1;
  return { revenue, count: counted.length, average: counted.length ? Math.round(revenue / counted.length) : 0, bestSeller: sku ? { sku, name: products.find((p) => p.sku === sku).name, qty } : null, byStatus };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PRODUCTS, ORDERS, SHIPPING, FREE_SHIPPING_FROM, TAX_RATE, FLOW, COUNTED, PROMOS, lowStock, restock, reserveStock, makePromos, priceOrder, transition, salesReport };
}
