const CONFIG = { freeShippingFrom: 75, shippingFee: 9.5 };
function shippingCost(subtotal) {
  return subtotal >= CONFIG.freeShippingFrom ? 0 : CONFIG.shippingFee;
}
console.log(shippingCost(80), shippingCost(20));
console.log(typeof CONFIG === "object" ? CONFIG.freeShippingFrom : "no config");
