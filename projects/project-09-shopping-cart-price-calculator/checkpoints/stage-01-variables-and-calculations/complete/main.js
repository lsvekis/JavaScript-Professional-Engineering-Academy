// Stage 1 · Variables and calculations
// Prices for the three products and the quantities in the cart.
const priceA = 25;
const priceB = 40;
const priceC = 15;
const qtyA = 2;
const qtyB = 1;
const qtyC = 0;

const discountPercent = 10; // the SAVE10 code gives 10% off
const taxRate = 0.1;        // 10% tax, charged after the discount

const subtotal = priceA * qtyA + priceB * qtyB + priceC * qtyC;
const discount = subtotal * discountPercent / 100;
const taxable = subtotal - discount;
const tax = taxable * taxRate;
const total = taxable + tax;

console.log("Subtotal:", subtotal);
console.log("Discount:", discount);
console.log("Tax:", tax);
console.log("Total:", total);
