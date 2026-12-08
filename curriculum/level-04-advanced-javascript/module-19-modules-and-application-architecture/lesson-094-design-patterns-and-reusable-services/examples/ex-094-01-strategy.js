const pricing = {
  regular: (total) => total,
  member: (total) => total * 0.95,
  sale: (total) => total >= 50 ? total - 10 : total
};
function checkout(items, strategy = "regular") {
  const subtotal = items.reduce((s, i) => s + i.price, 0);
  const rule = pricing[strategy];
  if (!rule) throw new Error("Unknown pricing: " + strategy);
  return strategy + ": $" + rule(subtotal).toFixed(2);
}
const items = [{ price: 24.99 }, { price: 15 }, { price: 12 }];
for (const s of ["regular", "member", "sale"]) console.log(checkout(items, s));
