// data.js · fictional customers and orders for practice. Provided.
const CUSTOMERS = [
  { id: "c1", name: "Aurora Cafe", country: "CA" },
  { id: "c2", name: "Birch Books", country: "US" },
  { id: "c3", name: "Cobalt Gym", country: "CA" },
  { id: "c4", name: "Dune Design", country: "UK" },
];
const ORDERS = [
  { id: "o1", customerId: "c1", date: "2026-07-05", items: [{ sku: "BEAN", qty: 10, price: 12 }, { sku: "CUP", qty: 50, price: 0.4 }] },
  { id: "o2", customerId: "c2", date: "2026-07-18", items: [{ sku: "PAPER", qty: 20, price: 3.5 }] },
  { id: "o3", customerId: "c1", date: "2026-08-02", items: [{ sku: "BEAN", qty: 12, price: 12 }] },
  { id: "o4", customerId: "c3", date: "2026-08-14", items: [{ sku: "TOWEL", qty: 30, price: 4 }] },
  { id: "o5", customerId: "c4", date: "2026-08-30", items: [{ sku: "PAPER", qty: 10, price: 3.5 }, { sku: "INK", qty: 2, price: 25 }] },
  { id: "o6", customerId: "c2", date: "2026-09-09", items: [{ sku: "PAPER", qty: 30, price: 3.5 }] },
  { id: "o7", customerId: "c1", date: "2026-09-21", items: [{ sku: "BEAN", qty: 8, price: 12 }, { sku: "CUP", qty: 100, price: 0.4 }] },
  { id: "o8", customerId: "c9", date: "2026-09-25", items: [{ sku: "INK", qty: 1, price: 25 }] },
];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { CUSTOMERS, ORDERS };
}
