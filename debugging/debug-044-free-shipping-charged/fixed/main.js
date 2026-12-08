const product = { name: "Ebook", shipping: 0 };
function shippingFor(p) {
  return p.shipping ?? 4.99;
}
const cost = shippingFor(product);
console.log(`${product.name} shipping: ${cost}`);
