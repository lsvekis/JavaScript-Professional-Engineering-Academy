const toCents = (dollars) => Math.round(dollars * 100);
const formatCents = (cents) => "$" + (cents / 100).toFixed(2);
console.log(formatCents(toCents(12.5)));
