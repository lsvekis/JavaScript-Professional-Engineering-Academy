// Stage 2 · Functions
// Money is rounded to cents so results such as 0.1 * 3 never show long decimals.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function lineTotal(price, quantity) {
  // TODO: return price times quantity, rounded with roundMoney
}

function discountAmount(subtotal, percent) {
  // TODO: return the discount for this percentage, rounded
}

function taxAmount(amount, rate) {
  // TODO: return amount times rate, rounded
}

function cartTotal(subtotal, discountPercent, taxRate) {
  // TODO: subtract the discount, then add tax on what is left. Round the result.
}

const subtotal = lineTotal(25, 2) + lineTotal(40, 1) + lineTotal(15, 0);
console.log("Subtotal:", subtotal);
console.log("Discount:", discountAmount(subtotal, 10));
console.log("Total:", cartTotal(subtotal, 10, 0.1));
console.log("Rounded:", roundMoney(0.1 * 3));
