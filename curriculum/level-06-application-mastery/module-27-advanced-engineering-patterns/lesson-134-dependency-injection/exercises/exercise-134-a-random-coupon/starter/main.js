function makeCoupon(prefix, random = Math.random) {
  return prefix + "-" + Math.floor(random() * 9000 + 1000);
}
const coupon = makeCoupon("SPRING");
console.log(coupon.length, coupon.startsWith("SPRING-"));
