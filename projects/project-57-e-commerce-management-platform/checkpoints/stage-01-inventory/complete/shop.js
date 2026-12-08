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
  // TODO (stage 2): an object of promotion strategies { label, discount(lines) → cents, freeShipping }: NONE, SAVE10 (10% of the subtotal, rounded), BULK (15% of each line with qty >= 5, rounded per line), SHIPFREE
  return {};
}

const PROMOS = makePromos();

// Prices an order in cents.
function priceOrder(order, products) {
  // TODO (stage 2): lines { sku, name, qty, unit, total }; unknown promo → Error('Unknown promo code "X".'); discount from the strategy; shipping SHIPPING below FREE_SHIPPING_FROM after discount (0 with freeShipping); tax = round(net × TAX_RATE); total = net + shipping + tax
  return { lines: [], subtotal: 0, discount: 0, shipping: 0, tax: 0, total: 0 };
}

// The only way an order changes status.
function transition(order, to, products) {
  // TODO (stage 3): FLOW[order.status] must include to ('Cannot change an order from x to y.'); paid reserves stock, refunded from paid returns it; return { order: { ...order, status: to }, products }
  return { order, products };
}

// The sales report.
function salesReport(orders, products) {
  // TODO (stage 3): for COUNTED orders: revenue (Σ totals), count, average (rounded), best seller { sku, name, qty } (most units); byStatus counts every order
  return { revenue: 0, count: 0, average: 0, bestSeller: null, byStatus: {} };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { PRODUCTS, ORDERS, SHIPPING, FREE_SHIPPING_FROM, TAX_RATE, FLOW, COUNTED, PROMOS, lowStock, restock, reserveStock, makePromos, priceOrder, transition, salesReport };
}
