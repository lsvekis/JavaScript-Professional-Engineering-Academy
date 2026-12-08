const rate = 1;
function applyRate(amount) {
  return Math.round(amount * rate);
}
function convertToEuro(amount) {
  const rate = 0.92;
  return `${amount} -> ${applyRate(amount)}`;
}
const line = convertToEuro(100);
console.log(line);
