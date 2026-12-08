const creators = {
  circle: (s) => Math.PI * s.r ** 2,
  square: (s) => s.side ** 2,
  rect: (s) => s.w * s.h
};
function createShape(spec) {
  const areaOf = creators[spec.type];
  if (!areaOf) throw new TypeError("Unknown shape: " + spec.type);
  const area = () => Math.round(areaOf(spec) * 100) / 100;
  return { type: spec.type, area, describe: () => spec.type + " area " + area() };
}
const specs = [{ type: "circle", r: 2 }, { type: "square", side: 3 }, { type: "rect", w: 2, h: 5 }];
for (const s of specs) console.log(createShape(s).describe());
