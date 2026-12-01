function shippingFor(total) {
  if (total >= 50) return 0;
  if (total >= 20) return 4.99;
  return 9.99;
}
console.log(shippingFor(75), shippingFor(30), shippingFor(10));
