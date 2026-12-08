function freeShipping() {
  const subtotal = Number(document.getElementById("subtotal").textContent);
  return !(subtotal < 50);
}
console.log("free shipping: " + freeShipping());
