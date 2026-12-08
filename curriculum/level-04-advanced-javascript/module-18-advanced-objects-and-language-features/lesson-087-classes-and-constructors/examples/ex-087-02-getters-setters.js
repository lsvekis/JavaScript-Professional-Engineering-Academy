class Product {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }
  get price() { return this._price; }
  set price(value) {
    if (typeof value !== "number" || value < 0) throw new RangeError("Price must be a positive number");
    this._price = value;
  }
  get label() { return this.name + " ($" + this.price.toFixed(2) + ")"; }
}
const pen = new Product("Gel pens", 3.25);
console.log(pen.label);
pen.price = 3.5;
console.log(pen.label);
try { pen.price = -1; } catch (e) { console.log(e.name + ": " + e.message); }
