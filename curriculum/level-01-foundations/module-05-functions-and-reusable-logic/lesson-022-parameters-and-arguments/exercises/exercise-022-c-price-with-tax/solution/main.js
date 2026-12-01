function printPrice(name, quantity, unitPrice, taxRate = 0.1) {
  const total = quantity * unitPrice * (1 + taxRate);
  console.log(`${name}: ${quantity} x $${unitPrice.toFixed(2)} + tax = $${total.toFixed(2)}`);
}
printPrice("Mug", 2, 8);
printPrice("Book", 1, 20, 0);
