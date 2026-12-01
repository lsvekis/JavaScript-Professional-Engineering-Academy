const currency = "USD";
function format(n) {
  return `${n} ${currency}`;
}
function europeanCheckout() {
  const currency = "EUR";
  return format(20);
}
console.log(europeanCheckout());
