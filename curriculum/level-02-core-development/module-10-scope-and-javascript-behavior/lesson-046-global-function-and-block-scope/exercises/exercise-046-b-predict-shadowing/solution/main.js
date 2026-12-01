const discount = 5;
function price(base) {
  const memberDiscount = 10;
  return base - discount - memberDiscount;
}
console.log(price(50), discount);
