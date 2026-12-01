function label({ name, price, currency = "USD" }) {
  return `${name}: ${price} ${currency}`;
}
console.log(label({ name: "Lamp", price: 30 }));
console.log(label({ name: "Mug", price: 8, currency: "EUR" }));
