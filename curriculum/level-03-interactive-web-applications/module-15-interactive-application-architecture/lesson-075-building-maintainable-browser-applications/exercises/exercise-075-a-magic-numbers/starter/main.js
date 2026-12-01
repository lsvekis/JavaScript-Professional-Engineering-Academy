function shippingCost(subtotal) {
  return subtotal >= 75 ? 0 : 9.5;
}
console.log(shippingCost(80), shippingCost(20));
console.log(typeof CONFIG === "object" ? CONFIG.freeShippingFrom : "no config");
