class Cart {
  constructor(owner) {
    this.owner = owner;
    this.items = [];
  }
  add(name, price, qty = 1) {
    this.items.push({ name, price, qty });
    return this;
  }
  total() {
    return this.items.reduce((sum, i) => sum + i.price * i.qty, 0);
  }
}
const cart = new Cart("Ada").add("Notebook", 4.5, 2).add("Desk lamp", 24.99);
console.log(cart.owner, cart.items.length, cart.total().toFixed(2));
console.log(typeof Cart, Object.hasOwn(cart, "total"), typeof Cart.prototype.total);
