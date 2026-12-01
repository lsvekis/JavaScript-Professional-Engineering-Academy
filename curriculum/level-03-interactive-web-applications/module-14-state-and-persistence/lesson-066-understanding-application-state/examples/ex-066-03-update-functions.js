const state = { cart: [] };
function addToCart(id) {
  const line = state.cart.find((l) => l.id === id);
  if (line) line.qty++;
  else state.cart.push({ id, qty: 1 });
}
function removeFromCart(id) {
  state.cart = state.cart.filter((l) => l.id !== id);
}
addToCart("lamp"); addToCart("lamp"); addToCart("desk"); removeFromCart("desk");
console.log(JSON.stringify(state.cart));
