// createShape(spec) builds objects from specs like { type: "circle", r: 2 } or { type: "square", side: 3 }
// Each shape has area() (rounded to 2 decimals) and describe() -> "circle area 12.57"
// Unknown types throw TypeError("Unknown shape: hexagon").
// Use a creators object keyed by type, not an if/else chain.
const specs = [{ type: "circle", r: 2 }, { type: "square", side: 3 }, { type: "rect", w: 2, h: 5 }];
for (const s of specs) console.log(createShape(s).describe());
