// Goal: the price after a 20% discount should be 80.
const price = 100;
const discount = 20;
const finalPrice = price - discount / 100;
console.log("discount / 100 =", discount / 100);
console.log("finalPrice =", finalPrice);
const fixedPrice = price - price * (discount / 100);
console.log("fixedPrice =", fixedPrice);
