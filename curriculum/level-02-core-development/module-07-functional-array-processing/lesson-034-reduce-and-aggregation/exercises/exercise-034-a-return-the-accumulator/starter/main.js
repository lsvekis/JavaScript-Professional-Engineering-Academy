const cart = [2.5, 4, 1.5];
const total = cart.reduce((sum, price) => {
  sum + price;
}, 0);
console.log("Total:", total);
