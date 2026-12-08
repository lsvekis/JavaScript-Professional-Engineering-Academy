function cartTotal(items) {
  return items.reduce((s, i) => s + i.price * i.qty, 0);
}
function showTotal(items) {
  const total = cartTotal(items);
  console.log("Your cart: $" + Number(total).toFixed(2));
}
showTotal([{ price: 3.25, qty: 2 }, { price: 15, qty: 1 }]);
