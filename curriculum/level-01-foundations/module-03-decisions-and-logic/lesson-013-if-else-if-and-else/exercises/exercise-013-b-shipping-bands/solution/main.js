const total = 65;
let shipping;
if (total >= 100) {
  shipping = 0;
} else if (total >= 50) {
  shipping = 4.99;
} else {
  shipping = 9.99;
}
console.log("Shipping:", shipping);
