async function getPrice(id) {
  const res = await fetch("https://api.example.com/products/" + id);
  const product = await res.json();
  return product.price;
}
async function main() {
  const price = await getPrice(1);
  console.log("Price: $" + price);
}
await main();
