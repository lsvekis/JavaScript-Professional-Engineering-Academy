class Rectangle {
  constructor(width, height) { this.width = width; this.height = height; }
  get area() { return this.width * this.height; }
  scale(f) { return new Rectangle(this.width * f, this.height * f); }
  static square(side) { return new Rectangle(side, side); }
  toString() { return this.width + "x" + this.height; }
}
const r = new Rectangle(3, 4);
console.log(String(r), r.area);
console.log(String(r.scale(2)), r.scale(2).area);
console.log(String(Rectangle.square(5)), Rectangle.square(5).area);
