const toCents = (text) => Math.round(Number(String(text).replace(/[$,\s]/g, "")) * 100);
const formatCents = (cents) => new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(cents / 100);
const prices = ["$0.10", "0.20", "1,299.99"];
const total = prices.map(toCents).reduce((a, b) => a + b, 0);
console.log(total, formatCents(total));
