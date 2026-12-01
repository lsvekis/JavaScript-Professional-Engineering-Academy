const age = 67;
const isTuesday = true;
let price;
if (age < 12) {
  price = 6;
} else if (age >= 65) {
  price = 7;
} else {
  price = 11;
}
if (isTuesday) {
  price -= 2;
}
console.log(`Ticket: ${price}`);
