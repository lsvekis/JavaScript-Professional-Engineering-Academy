const base = { greet() { return "Hello from base"; }, kind: "base" };
const middle = Object.create(base);
middle.kind = "middle";
const leaf = Object.create(middle);
console.log(leaf.kind);
console.log(leaf.greet());
console.log(Object.getPrototypeOf(leaf) === middle);
console.log(Object.getPrototypeOf(middle) === base);
console.log(Object.getPrototypeOf(Object.getPrototypeOf(base)));
