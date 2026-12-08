async function getProduct(id) {
  const res = await fetch("https://api.example.com/products/" + id);
  return res.json();
}
async function orderSummary(ids) {
  const products = await Promise.all(ids.map(getProduct));
  const total = products.reduce((sum, p) => sum + p.price, 0);
  return products.length + " items, $" + total.toFixed(2);
}
console.log(await orderSummary([1, 2, 5]));
