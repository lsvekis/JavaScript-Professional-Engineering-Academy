const priceA = 25, priceB = 40, priceC = 15;
const qtyA = 2, qtyB = 1, qtyC = 3;
console.group("Cart");
console.log("Product A:", priceA * qtyA);
console.log("Product B:", priceB * qtyB);
console.log("Product C:", priceC * qtyC);
console.groupEnd();
console.log("Total:", priceA * qtyA + priceB * qtyB + priceC * qtyC);
