const rate = 1;
function applyRate(amount, rateToUse) {
  return Math.round(amount * rateToUse);
}
function convertToEuro(amount) {
  const rate = 0.92;
  return `${amount} -> ${applyRate(amount, rate)}`;
}
const line = convertToEuro(100);
console.log(line);
