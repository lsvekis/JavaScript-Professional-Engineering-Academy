async function price(id) {
  const res = await fetch("https://api.example.com/products/" + id);
  return (await res.json()).price;
}
async function cartTotal(ids) {
  const prices = await Promise.all(ids.map(price));
  return prices.reduce((sum, p) => sum + p, 0);
}
const total = await cartTotal([1, 4, 6]);
console.log("Total: $" + total.toFixed(2));
