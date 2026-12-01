const cart = {
  items: [4, 10, 6],
  discount: 0.1,
  total() {
    const sum = this.items.reduce((a, b) => a + b, 0);
    return sum * (1 - this.discount);
  }
};
console.log(cart.total());
cart.items.push(10);
console.log(cart.total());
