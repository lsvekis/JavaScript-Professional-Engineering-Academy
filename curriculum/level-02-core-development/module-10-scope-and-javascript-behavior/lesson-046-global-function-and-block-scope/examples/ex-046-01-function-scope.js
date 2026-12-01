function addTax(price) {
  const rate = 0.2;
  return price + price * rate;
}
console.log(addTax(10));
console.log(typeof rate);
