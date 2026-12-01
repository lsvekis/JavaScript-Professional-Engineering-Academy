const toCents = function (dollars) {
  return Math.round(dollars * 100);
};
const formatCents = function (cents) {
  return "$" + (cents / 100).toFixed(2);
};
console.log(formatCents(toCents(12.5)));
