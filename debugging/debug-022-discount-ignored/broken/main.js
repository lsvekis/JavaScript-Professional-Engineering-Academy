function finalPrice(price, rate = 0.1) {
  const discount = 0.1;
  const final = price * (1 - discount);
  console.log(`Final: $${final}`);
  return final;
}
const result = finalPrice(80, 0.25);
