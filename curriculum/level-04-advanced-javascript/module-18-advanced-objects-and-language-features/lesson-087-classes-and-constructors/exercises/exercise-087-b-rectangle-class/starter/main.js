// class Rectangle(width, height)
//   get area     -> width * height
//   scale(f)     -> a NEW Rectangle with both sides multiplied by f
//   static square(side) -> a Rectangle with equal sides
//   toString()   -> "3x4"
const r = new Rectangle(3, 4);
console.log(String(r), r.area);
console.log(String(r.scale(2)), r.scale(2).area);
console.log(String(Rectangle.square(5)), Rectangle.square(5).area);
