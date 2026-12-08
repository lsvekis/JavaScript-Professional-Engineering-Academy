function addToCart(body) {
  const qty = Number(body.qty);
  if (!Number.isInteger(qty) || qty < 1 || qty > 10) return "Invalid quantity";
  return "Added " + qty + " × " + body.sku;
}
console.log(addToCart({ sku: "pen", qty: "2" }));
console.log(addToCart({ sku: "pen", qty: "-50" }));
