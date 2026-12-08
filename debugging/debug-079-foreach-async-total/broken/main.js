async function price(id) {
  const res = await fetch("https://api.example.com/products/" + id);
  return (await res.json()).price;
}
async function cartTotal(ids) {
  let total = 0;
  ids.forEach(async (id) => {
    total += await price(id);
  });
  return total;
}
const total = await cartTotal([1, 4, 6]);
console.log("Total: $" + total.toFixed(2));
