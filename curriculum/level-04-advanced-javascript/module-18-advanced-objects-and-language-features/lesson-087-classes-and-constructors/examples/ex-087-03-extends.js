class Shape {
  constructor(name) { this.name = name; }
  area() { return 0; }
  describe() { return this.name + " with area " + this.area().toFixed(1); }
}
class Circle extends Shape {
  constructor(r) { super("Circle"); this.r = r; }
  area() { return Math.PI * this.r ** 2; }
}
class Rect extends Shape {
  constructor(w, h) { super("Rectangle"); this.w = w; this.h = h; }
  area() { return this.w * this.h; }
  describe() { return super.describe() + " (" + this.w + "x" + this.h + ")"; }
}
for (const s of [new Circle(1), new Rect(2, 3)]) console.log(s.describe());
console.log(new Rect(1, 1) instanceof Shape);
