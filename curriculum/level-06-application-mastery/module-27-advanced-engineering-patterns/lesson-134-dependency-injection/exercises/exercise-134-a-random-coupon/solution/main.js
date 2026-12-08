function makeCoupon(prefix, random = Math.random) {
  return prefix + "-" + Math.floor(random() * 9000 + 1000);
}
const coupon = makeCoupon("SPRING", () => 0.5);
console.log(coupon);
