function splitKeys(obj) {
  const own = [], inherited = [];
  for (const key in obj) (Object.hasOwn(obj, key) ? own : inherited).push(key);
  return { own, inherited };
}
const base = { color: "blue", size: "M" };
const shirt = Object.create(base);
shirt.size = "L";
shirt.price = 20;
console.log(splitKeys(shirt));
