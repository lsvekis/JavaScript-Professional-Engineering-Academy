// toCents(text) converts "$12.30", "12.3", "0.10" or "1,299.99" to whole cents (1230, 1230, 10, 129999).
// formatCents(cents) returns "$12.30" style text with two decimals and thousands separators ("$1,299.99").
const prices = ["$0.10", "0.20", "1,299.99"];
const total = prices.map(toCents).reduce((a, b) => a + b, 0);
console.log(total, formatCents(total));
