const discounts = {
  none: (total) => total,
  percent10: (total) => total * 0.9,
  over50: (total) => (total >= 50 ? total - 10 : total)
};
function checkout(total, discountName) {
  const strategy = discounts[discountName];
  if (!strategy) throw new Error("Unknown discount: " + discountName);
  return strategy(total).toFixed(2);
}
console.log(checkout(60, "none"));
console.log(checkout(60, "percent10"));
console.log(checkout(60, "over50"));
try { checkout(60, "vip"); } catch (e) { console.log(e.message); }
