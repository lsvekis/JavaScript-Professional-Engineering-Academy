// data.js · fictional bank transactions and starting rules for practice. Provided.
const TRANSACTIONS = [
  { id: 1, date: "2026-09-02", description: "FRESHMART GROCERY 112", amount: 64.2 },
  { id: 2, date: "2026-09-03", description: "Metro Transit Pass", amount: 98 },
  { id: 3, date: "2026-09-05", description: "Cafe Lumen", amount: 6.75 },
  { id: 4, date: "2026-09-12", description: "Freshmart Grocery 087", amount: 41.3 },
  { id: 5, date: "2026-09-20", description: "Streamly Subscription", amount: 12.99 },
  { id: 6, date: "2026-10-01", description: "City Power Utility", amount: 71.45 },
  { id: 7, date: "2026-10-04", description: "Cafe Lumen", amount: 4.5 },
  { id: 8, date: "2026-10-09", description: "Bookshop on Elm", amount: 23 },
];
const RULES = [
  { keyword: "grocery", category: "Groceries" },
  { keyword: "transit", category: "Transport" },
  { keyword: "cafe", category: "Eating out" },
  { keyword: "utility", category: "Bills" },
];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { TRANSACTIONS, RULES };
}
