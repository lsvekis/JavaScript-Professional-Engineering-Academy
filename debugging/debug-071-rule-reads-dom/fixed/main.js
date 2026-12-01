const cart = [{ price: 20, qty: 1 }, { price: 6, qty: 2 }];
const subtotal = (lines) => lines.reduce((s, l) => s + l.price * l.qty, 0);
function freeShipping(lines) {
  return subtotal(lines) >= 50;
}
document.getElementById("subtotal").textContent = "$" + subtotal(cart).toFixed(2);
console.log("free shipping: " + freeShipping(cart));
