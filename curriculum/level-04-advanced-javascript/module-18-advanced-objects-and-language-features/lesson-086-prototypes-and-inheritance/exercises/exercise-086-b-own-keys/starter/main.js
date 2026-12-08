// splitKeys(obj) returns { own: [...], inherited: [...] } using for...in and Object.hasOwn.
function splitKeys(obj) {
  // TODO
}
const base = { color: "blue", size: "M" };
const shirt = Object.create(base);
shirt.size = "L";
shirt.price = 20;
console.log(splitKeys(shirt));
