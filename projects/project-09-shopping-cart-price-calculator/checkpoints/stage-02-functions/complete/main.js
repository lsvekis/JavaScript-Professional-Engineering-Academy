// Stage 2 · Functions
// Money is rounded to cents so results such as 0.1 * 3 never show long decimals.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function lineTotal(price, quantity) {
  return roundMoney(price * quantity);
}

function discountAmount(subtotal, percent) {
  return roundMoney(subtotal * percent / 100);
}

function taxAmount(amount, rate) {
  return roundMoney(amount * rate);
}

function cartTotal(subtotal, discountPercent, taxRate) {
  const taxable = subtotal - discountAmount(subtotal, discountPercent);
  return roundMoney(taxable + taxAmount(taxable, taxRate));
}

const subtotal = lineTotal(25, 2) + lineTotal(40, 1) + lineTotal(15, 0);
console.log("Subtotal:", subtotal);
console.log("Discount:", discountAmount(subtotal, 10));
console.log("Total:", cartTotal(subtotal, 10, 0.1));
console.log("Rounded:", roundMoney(0.1 * 3));
