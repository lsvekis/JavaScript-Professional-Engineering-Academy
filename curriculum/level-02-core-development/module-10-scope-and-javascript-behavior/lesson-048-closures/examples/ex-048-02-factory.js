function makeDiscount(percent) {
  return (price) => price - (price * percent) / 100;
}
const tenOff = makeDiscount(10);
const halfOff = makeDiscount(50);
console.log(tenOff(80), halfOff(80));
