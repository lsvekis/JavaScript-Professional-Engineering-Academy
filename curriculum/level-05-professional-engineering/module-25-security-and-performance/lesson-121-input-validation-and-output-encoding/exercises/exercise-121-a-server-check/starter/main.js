// The HTML form has min="1" max="10" on the quantity field, so the developer trusted it.
function addToCart(body) {
  const qty = Number(body.qty);
  return "Added " + qty + " × " + body.sku;
}
console.log(addToCart({ sku: "pen", qty: "2" }));
console.log(addToCart({ sku: "pen", qty: "-50" }));
